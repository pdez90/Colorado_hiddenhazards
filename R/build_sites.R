# R port of pipeline/build_sites.py: cluster geocoded directory records into sites (30 m) and compare every site with the
# regulatory inventories (EPA FRS/TRI/RCRA/Superfund, CDPHE cleanup programs) -> "Not on any list" etc.
#   Rscript R/build_sites.R [geocodes.csv]
# Inputs : work/inv/records_linked.csv (directory records with establishment IDs; written by pipeline/link.py)
#          work/geo/tiger_results.csv  (geo_key, lat, lon, geo_quality; or the output of R/geocode_tiger.R in the same layout)
#          work/inv/reg.csv            (regulatory inventories; written by pipeline/build_reg.py)
# Output : work/inv/sites_R.csv, work/inv/records_sites_R.csv
suppressPackageStartupMessages({ library(data.table); library(sf); library(igraph) })
source("R/fuzz.R")
RE <- 6371000; rad <- function(x) x * pi / 180
hav <- function(la1, lo1, la2, lo2) { a <- sin((rad(la2) - rad(la1)) / 2)^2 + cos(rad(la1)) * cos(rad(la2)) * sin((rad(lo2) - rad(lo1)) / 2)^2; 2 * RE * asin(pmin(1, sqrt(a))) }
# connected components of points within 30 m, with the across-the-street parity rule. P: data.table ordered by lat with lat, lon,
# base (direction + street core) and num (house number). Returns the component membership (same logic as the union-find in Python).
cluster_points <- function(P) {
  edges <- list(); dlat <- 30 / RE * 180 / pi
  for (i in seq_len(nrow(P))) {
    j <- i + 1; while (j <= nrow(P) && P$lat[j] - P$lat[i] <= dlat) j <- j + 1
    if (j > i + 1) { k <- (i + 1):(j - 1); k <- k[hav(P$lat[i], P$lon[i], P$lat[k], P$lon[k]) <= 30]
      across <- P$base[k] == P$base[i] & !is.na(P$num[k]) & !is.na(P$num[i]) & (P$num[k] %% 2) != (P$num[i] %% 2); k <- k[!across]
      if (length(k)) edges[[length(edges) + 1]] <- cbind(i, k) }
  }
  E <- if (length(edges)) do.call(rbind, edges) else matrix(integer(), 0, 2)
  gr <- make_empty_graph(nrow(P), directed = FALSE) |> add_edges(as.vector(t(E)))
  components(gr)$membership
}
# words that carry no identity: legal forms, generic trade words and Colorado place names (two-word names first, so 'COLORADO SPRINGS'
# goes before 'COLORADO' can match alone). Identical to STOP in pipeline/build_sites.py.
STOP <- paste0("\\b(GRAND JUNCTION|FORT COLLINS|COLORADO SPRINGS|THE|INC|CO|CORP|CORPORATION|COMPANY|LLC|LTD|MFG|MANUFACTURING|OF|AND|DIV|DIVISION|INCORPORATED",
               "|INDUSTRIES|SYSTEMS|PRODUCTS|CASTINGS|PRECISION|ENTERPRISES|SERVICES|SUPPLY",
               "|COLORADO|DENVER|AURORA|BOULDER|PUEBLO|MONTROSE|ENGLEWOOD|LITTLETON|GOLDEN|LAKEWOOD|ARVADA|WESTMINSTER|LONGMONT|LOVELAND|GREELEY)\\b")
nn <- function(s) { s <- gsub("[^A-Z0-9 ]", " ", toupper(ifelse(is.na(s), "", s))); s <- gsub(STOP, " ", s, perl = TRUE); trimws(gsub("\\s+", " ", s)) }
# Same firm? token_set_ratio scores 100 whenever one token set is a subset of the other, so one shared word ('CRYSTAL', 'SERUM') used to
# match. A match needs either (a) token_set_ratio >= 88 AND at least two shared informative tokens, or (b) token_sort_ratio >= 88 (the
# whole names agree up to word order and OCR noise). Identical to name_match() in pipeline/build_sites.py.
name_match <- function(a, b) { if (!nzchar(a) || !nzchar(b)) return(FALSE); if (fz_token_sort_ratio(a, b) >= 88) return(TRUE)
  fz_token_set_ratio(a, b) >= 88 && fz_shared_tokens(a, b) >= 2 }
BASIS <- c("same entity (name or address)", "inside a cleanup boundary", "nearby record only", "none")
# the whole names agree: used where no location supports the name (whole_name_match in pipeline/build_sites.py)
sorted_name <- function(x) vapply(x, function(s) paste(sort(toks(s), method = "radix"), collapse = " "), "", USE.NAMES = FALSE)
# A, B: names with their words sorted (sorted_name). For each of A: does its whole name match any of B? Pairs whose lengths alone rule out
# 88% are skipped, which changes no result.
whole_match_any <- function(A, B) {
  B <- B[nzchar(B)]; out <- logical(length(A)); if (!length(B) || !length(A)) return(out)
  la <- nchar(A); lb <- nchar(B); w <- which(nzchar(A) & la * 1.28 >= min(lb) & la <= 1.28 * max(lb)); if (!length(w)) return(out)
  D <- utils::adist(A[w], B, costs = list(insertions = 1, deletions = 1, substitutions = 2))
  out[w] <- rowSums(100 * (1 - D / outer(la[w], lb, "+")) >= 88) > 0; out
}
whole_name_match <- function(a, b) whole_match_any(sorted_name(a), sorted_name(b))
# beyond 250 m a record with the site's number, direction, street name and ZIP is the same address when both print the same street type, or
# when the types do not conflict and the firm's name matches (same_address_far in pipeline/build_sites.py)
same_address_far <- function(type_a, type_b, names, reg_name) (nzchar(type_a) && type_a == type_b) ||
  (!(nzchar(type_a) && nzchar(type_b) && type_a != type_b) && any(vapply(names, function(n) name_match(reg_name, n), TRUE)))
match_basis <- function(b) if ("entity" %in% b) BASIS[1] else if ("boundary" %in% b) BASIS[2] else if ("prox" %in% b) BASIS[3] else BASIS[4]
REP <- c(STREET = "ST", AVENUE = "AVE", AV = "AVE", BOULEVARD = "BLVD", ROAD = "RD", DRIVE = "DR", PLACE = "PL", COURT = "CT", NORTH = "N",
         SOUTH = "S", EAST = "E", WEST = "W", HIGHWAY = "HWY", PARKWAY = "PKWY", CIRCLE = "CIR", LANE = "LN")
norm_street <- function(s) vapply(strsplit(gsub("[^A-Z0-9 ]", " ", sub("^(\\s*[0-9]+[A-Z]?)\\s*1/2\\b", "\\1", toupper(ifelse(is.na(s), "", s)), perl = TRUE)), " "), function(t) {
  t <- t[nzchar(t)]; r <- REP[t]; paste(ifelse(is.na(r), t, r), collapse = " ") }, "")

# Row number -> geo_key of the located listing one digit away (see twin_keys() in pipeline/build_sites.py; same rule, same tie-break).
twin_keys <- function(df) {
  alpha <- function(x) gsub("[0-9]", "#", x); digits <- function(x) gsub("[^0-9]", "", x)
  ends <- function(x) cumsum(nchar(regmatches(x, gregexpr("[0-9]+", x))[[1]]))      # positions of the last digit of each number
  one_inner <- function(a, b) {        # one digit differs, not the last digit of its number (as in Python)
    if (alpha(a) != alpha(b)) return(FALSE); da <- strsplit(digits(a), "")[[1]]; db <- strsplit(digits(b), "")[[1]]
    if (length(da) != length(db)) return(FALSE); k <- which(da != db); length(k) == 1 && !(k %in% ends(a)) }
  amb <- grepl("dirambig", ifelse(is.na(df$geo_quality), "", df$geo_quality))
  ok <- !is.na(df$estab_id) & !is.na(df$street_n) & df$street_n != ""
  out <- character(); idx <- which(ok)
  for (g in split(idx, df$estab_id[idx])) {
    loc <- df$located[g]; if (all(loc) || !any(loc)) next
    L <- g[loc]
    for (i in g[!loc]) {
      if (amb[i] || !nzchar(digits(df$street_n[i]))) next
      one <- vapply(df$street_n[L], function(b) one_inner(df$street_n[i], b), logical(1))
      same_city <- (is.na(df$city_g[L]) & is.na(df$city_g[i])) | (!is.na(df$city_g[L]) & !is.na(df$city_g[i]) & df$city_g[L] == df$city_g[i])
      k <- df$geo_key[L][same_city & one]
      if (length(k)) { tb <- table(k); top <- names(tb)[tb == max(tb)]; out[as.character(i)] <- min(top) }
    }
  }
  out
}

# The run (inputs from work/, outputs to work/inv/sites_R.csv). Skipped when TESTING is defined, so tests/geocoding can source the
# functions above without the pipeline inputs.
if (!exists("TESTING") && !nzchar(Sys.getenv("AUDIT_TESTING"))) {
  args <- commandArgs(trailingOnly = TRUE); geo_f <- if (length(args)) args[1] else "work/geo/tiger_results.csv"
  df <- fread("work/inv/records_linked.csv", colClasses = c(zip5 = "character", sic = "character", est = "character", size = "character"), na.strings = "")
  # edition set: config/editions.json restricts the directory to the editions whose scans are complete (see R/edition_coverage.R)
  if (file.exists("config/editions.json")) { ED <- jsonlite::fromJSON("config/editions.json")
    if (identical(ED$mode, "complete")) { n0 <- nrow(df); df <- df[year %in% ED$complete_editions]; message("edition set 'complete': ", nrow(df), " of ", n0, " records kept from ", length(ED$complete_editions), " editions") } }
  geo <- fread(geo_f, na.strings = "")
  df$row <- seq_len(nrow(df)); df <- merge(df, geo, by = "geo_key", all.x = TRUE); setorder(df, row)   # keep record order (ties as in Python)
  q <- fifelse(is.na(df$geo_quality), "none", df$geo_quality)
  # as in pipeline/build_sites.py: an unresolved plain-vs-directional street (_dirambig) is not placed (zip_centroid); _dirzip / _dirtype
  # resolved it (exact); _dirsplit (glued direction letter split off) is approximate
  df$geo_level <- fifelse(grepl("dirambig", q), "zip_centroid",
                  fifelse(grepl("range_interp", q) & !grepl("fuzzy|nearzips|trim|dirloose|sufloose|dirsplit", q), "address",
                  fifelse(grepl("range_interp|street_nearest", q), "address_approx",
                  fifelse(q %in% c("zip_centroid", "city_centroid"), q, "none"))))
  df$placed_loose <- grepl("fuzzy|nearzips|trim|dirloose|sufloose|street_nearest", q)
  df$located <- df$geo_level %in% c("address", "address_approx")
  # as twin_keys() in pipeline/build_sites.py: an unlocated listing whose street differs in exactly one digit from a located listing of
  # the same establishment and town ('12280 W 90TH PL' / '12280 W 50TH PL') takes that listing's address key, and with it the point
  tw <- twin_keys(df)
  df$geo_twin <- FALSE
  if (length(tw)) {
    df$geo_twin[as.integer(names(tw))] <- TRUE; df$geo_key[as.integer(names(tw))] <- unname(tw)
    df <- df[, setdiff(names(df), c(setdiff(names(geo), "geo_key"), "geo_level", "placed_loose", "located")), with = FALSE]
    df <- merge(df, geo, by = "geo_key", all.x = TRUE); setorder(df, row)
    q <- fifelse(is.na(df$geo_quality), "none", df$geo_quality)
    df$geo_level <- fifelse(grepl("dirambig", q), "zip_centroid",
                    fifelse(grepl("range_interp", q) & !grepl("fuzzy|nearzips|trim|dirloose|sufloose|dirsplit", q), "address",
                    fifelse(grepl("range_interp|street_nearest", q), "address_approx",
                    fifelse(q %in% c("zip_centroid", "city_centroid"), q, "none"))))
    df$placed_loose <- grepl("fuzzy|nearzips|trim|dirloose|sufloose|street_nearest", q)
    df$located <- df$geo_level %in% c("address", "address_approx")
  }
  message("listings placed at the address of the same establishment one digit away: ", length(tw))
  df$hazard_any <- df$fe_hazard | df$ext_hazard
  # ---- sites: connected components of geocoded points within 30 m of each other; points on the same street with odd and even house
  # numbers (opposite sides of the street, 24 m apart after the geocoder's 12 m offset) are never linked directly
  e <- new.env(); sys.source("R/geocode_tiger.R", envir = e)        # the geocoder's address parser
  pts <- unique(df[located == TRUE, .(geo_key, lat, lon, street_n)], by = "geo_key")
  pp <- lapply(pts$street_n, e$parse_addr)
  pts$num <- vapply(pp, function(a) a$num, 0); pts$base <- vapply(pp, function(a) trimws(paste(a$pre, a$core)), "")
  o <- order(pts$lat); P <- pts[o]
  P$comp <- cluster_points(P)
  P$site_id <- sprintf("S%05d", match(P$comp, unique(P$comp[order(P$geo_key)])) - 1L)   # IDs are arbitrary; compare by geo_key
  df <- merge(df, P[, .(geo_key, site_id)], by = "geo_key", all.x = TRUE); setorder(df, row)
  splitsec <- function(x) { x <- unlist(strsplit(x[!is.na(x)], "; ", fixed = TRUE)); sort(unique(x[nzchar(x)])) }
  S <- df[!is.na(site_id), {
    la <- mean(lat); lo <- mean(lon); lvl <- c(address = 1, address_approx = 2)[geo_level]; b <- order(geo_twin, lvl, year)[1]   # a twin's street number is misread
    h <- .SD[hazard_any == TRUE]
    ha <- if (nrow(h)) h else .SD; ha <- ha[geo_twin == FALSE & !is.na(street_n) & nzchar(street_n)]; e0 <- function(v) ifelse(is.na(v), "", v)
    # every address the site is matched on: the published one and each address of its hazardous firms, as in Python
    adr <- unique(rbind(data.table(a = e0(street_n[b]), z = e0(zip5[b]), c = e0(city_g[b])), ha[, .(a = street_n, z = e0(zip5), c = e0(city_g))]))
    .(lat = la, lon = lo, spread_m = max(RE * sqrt(rad(lat - la)^2 + (rad(lon - lo) * cos(rad(la)))^2)),
      address = street_n[b], city = city_g[b], zip = zip5[b],
      geo_level = if (any(geo_level == "address")) "address" else "address_approx",
      placed_loose = all(placed_loose | !located),
      first_year = min(year), last_year = max(year), n_editions = uniqueN(year),
      n_establishments = uniqueN(estab_id), n_hazard_establishments = uniqueN(h$estab_id),
      fe_hazard = any(fe_hazard), ext_hazard = any(ext_hazard),
      fe_sectors = paste(splitsec(fe_sectors), collapse = "; "), ext_sectors = paste(splitsec(ext_sectors), collapse = "; "),
      hazard_years = paste(sort(unique(h$year)), collapse = ";"),
      industry_evidence = if (any(h$sic_source %in% c("directory", "naics"))) "printed" else "inferred",
      # names for the inventory name match: the hazardous firms' names only (a retailer or office that later shared the address must not
      # make the site 'known' through its own RCRA notification); a site without a hazardous firm keeps all names (as in Python)
      addresses = list(adr),
      names_n = list(sort(unique({ nm <- if (nrow(h)) h$name_n else name_n; nm[!is.na(nm) & nzchar(nm)] }), method = "radix")))
  }, by = site_id]
  # ---- regulatory comparison
  reg <- fread("work/inv/reg.csv", colClasses = c(zip = "character"), na.strings = "")
  reg$nn <- nn(reg$name); reg$street_n <- norm_street(reg$address); reg$zip5 <- substr(ifelse(is.na(reg$zip), "", reg$zip), 1, 5)
  # the address key drops the street type and any unit ('230 YUMA ST STE 4' -> '230 YUMA'), as in Python: directories rarely print the type
  addr_key <- function(x) vapply(x, function(s) { a <- e$parse_addr(s); if (is.na(a$num)) trimws(s) else trimws(gsub("\\s+", " ", paste(a$num, a$pre, a$core))) }, "", USE.NAMES = FALSE)
  reg$akey <- addr_key(reg$street_n)
  addr_type <- function(x) vapply(x, function(s) { t <- e$parse_addr(s)$suf; if (is.null(t) || is.na(t)) "" else t }, "", USE.NAMES = FALSE)
  reg$atype <- addr_type(reg$street_n)
  # number and street name only (no direction, type or unit), for records within 250 m: the same address written with another ZIP or
  # town, or with the direction on one side only (19 Nov 2026), as loose_key() in pipeline/build_sites.py
  loose_key <- function(x) vapply(x, function(s) { a <- e$parse_addr(s); if (is.na(a$num) || is.na(a$core) || !nzchar(a$core)) "" else paste(a$num, a$core) }, "", USE.NAMES = FALSE)
  reg$lkey <- loose_key(reg$street_n)
  AD <- rbindlist(S$addresses, idcol = "k"); AD[, `:=`(akey = addr_key(a), lkey = loose_key(a), atype = addr_type(a), c = toupper(trimws(c)))]; setkey(AD, k)
  reg$city_u <- toupper(trimws(ifelse(is.na(reg$city), "", reg$city)))
  src_lab <- function(x) sub("CDPHE_", "CDPHE ", sub("EPA_", "", x))
  R <- reg[!is.na(lat) & !is.na(lon)][order(lat)]
  sf_use_s2(FALSE)
  PG <- reg[!is.na(geom_wkt)]
  # cleanup boundaries in metres (UTM 13N), as in Python: inside = the point lies in the polygon; near = within 40 m of a polygon that
  # does not contain it (counted as a nearby record at that distance)
  NEAR_BOUNDARY_M <- 40
  PGs <- if (nrow(PG)) st_transform(st_make_valid(st_as_sfc(PG$geom_wkt, crs = 4326)), 26913) else NULL
  spts <- st_transform(st_as_sfc(lapply(seq_len(nrow(S)), function(i) st_point(c(S$lon[i], S$lat[i]))), crs = 4326), 26913)
  inside <- if (!is.null(PGs)) suppressMessages(st_within(spts, PGs)) else replicate(nrow(S), integer(), simplify = FALSE)
  near_b <- if (!is.null(PGs)) { w <- suppressMessages(st_is_within_distance(spts, PGs, NEAR_BOUNDARY_M))
    lapply(seq_along(w), function(k) { j <- setdiff(w[[k]], inside[[k]]); if (!length(j)) return(list(j = integer(), m = numeric()))
      list(j = j, m = as.numeric(st_distance(spts[k], PGs[j]))[seq_along(j)]) }) } else replicate(nrow(S), list(j = integer(), m = numeric()), simplify = FALSE)
  RULES <- c(cleanup = 75, tri = 100, rcra_handler = 40, other_epa = 40, solid_waste = 75)
  key_zip <- paste(reg$akey, reg$zip5, sep = "|"); key_city <- paste(reg$akey, reg$city_u, sep = "|")
  # row numbers by key, looked up instead of scanning the register for every address (row order kept)
  index <- function(key) list2env(split(seq_along(key), key), hash = TRUE)
  look <- function(ix, key) if (!is.na(key) && nzchar(key)) { v <- ix[[key]]; if (is.null(v)) integer() else v } else integer()
  ix_zip <- index(key_zip); ix_city <- index(key_city); lk <- reg$lkey; lk[is.na(reg$lat) | !nzchar(lk)] <- NA; ix_loose <- index(lk)
  rv_key <- character(); rv_reg <- integer()
  if (file.exists("data/raw/known_match_review.csv") && "src_id" %in% names(reg)) {
    rv <- fread("data/raw/known_match_review.csv", colClasses = "character", na.strings = NULL); rv <- rv[verdict == "same"]
    j <- match(paste(rv$reg_source, rv$reg_src_id), paste(reg$source, reg$src_id))
    rv_key <- paste(rv$site_akey, toupper(trimws(rv$site_city)), sep = "|")[!is.na(j)]; rv_reg <- j[!is.na(j)]
  }
  # records without a usable point are matched by name within the site's ZIP or town (20 Nov 2026), as in pipeline/build_sites.py
  np_ok <- which(is.na(reg$lat) & nzchar(reg$nn)); np_srt <- character(nrow(reg)); np_srt[np_ok] <- sorted_name(reg$nn[np_ok]); np_zip <- reg$zip5[np_ok]; np_city <- reg$city_u[np_ok]
  dl <- 250 / RE * 180 / pi
  res <- vector("list", nrow(S))
  for (k in seq_len(nrow(S))) {
    s <- S[k]; lo_i <- findInterval(s$lat - dl, R$lat) + 1; hi_i <- findInterval(s$lat + dl, R$lat)
    ii <- if (hi_i >= lo_i) lo_i:hi_i else integer()
    if (length(ii)) { d <- hav(s$lat, s$lon, R$lat[ii], R$lon[ii]); keep <- d <= 250; ii <- ii[keep]; d <- d[keep]; o2 <- order(d); ii <- ii[o2]; d <- d[o2] } else d <- numeric()
    names <- nn(unlist(s$names_n))
    am <- integer(); site_i <- k; Ak <- AD[.(site_i)]   # not AD[.(k)]: inside [ ] k is the table's own column
    for (q in seq_len(nrow(Ak))) {
      hit <- if (nzchar(Ak$z[q])) look(ix_zip, paste(Ak$akey[q], Ak$z[q], sep = "|")) else integer(); byzip <- length(hit) > 0
      if (!byzip) hit <- look(ix_city, paste(Ak$akey[q], Ak$c[q], sep = "|"))   # blank ZIP: street + city
      # within 250 m (or without a point) the key is enough; further away the ZIP must agree and the street type or name confirm it, as in Python
      if (length(hit)) hit <- hit[vapply(hit, function(j) is.na(reg$lat[j]) || hav(s$lat, s$lon, reg$lat[j], reg$lon[j]) <= 250 ||
                                           (byzip && same_address_far(Ak$atype[q], reg$atype[j], names, reg$nn[j])), TRUE)]
      am <- union(am, hit)
      if (nzchar(Ak$lkey[q])) { lm <- look(ix_loose, Ak$lkey[q]); lm <- lm[hav(s$lat, s$lon, reg$lat[lm], reg$lon[lm]) <= 250]; am <- union(am, lm) }
      # author-reviewed matches (data/raw/known_match_review.csv), as in pipeline/build_sites.py
      if (length(rv_key)) am <- union(am, rv_reg[rv_key == paste(Ak$akey[q], Ak$c[q], sep = "|")])
    }
    sc <- toupper(trimws(ifelse(is.na(s$city), "", s$city)))
    npc <- np_ok[(!is.na(s$zip) & nzchar(s$zip) & np_zip == s$zip) | (nzchar(sc) & np_city == sc)]
    npc <- setdiff(npc, am)
    npm <- if (length(names) && length(npc)) npc[whole_match_any(np_srt[npc], sorted_name(names))] else integer()
    rec <- list(); basis <- character()   # evidence behind every hit, over all tiers: 'entity' (name or address), 'boundary', 'prox'
    for (tier in names(RULES)) {
      ct <- R$tier[ii] == tier; cj <- ii[ct]; cd <- d[ct]
      # the radius grows by the spread of the site's member points. Approximately located sites used to get the full 250 m radius for this
      # proximity test; that did not make their point more accurate, it only let any record in the neighbourhood (a pharmacy's RCRA
      # notification) make the site 'known'; name and address matches do not depend on the point. Base radii for every site, as in Python.
      r_eff <- min(250, RULES[[tier]] + s$spread_m)
      nmok <- vapply(seq_along(cj), function(m) length(names) > 0 && nzchar(R$nn[cj[m]]) && any(vapply(names, function(n) name_match(R$nn[cj[m]], n), TRUE)), TRUE)
      hits <- c(sprintf("%s [%s; name match, %d m]", R$name[cj[nmok]], src_lab(R$source[cj[nmok]]), as.integer(cd[nmok])),
                sprintf("%s [%s; %d m]", R$name[cj[!nmok & cd <= r_eff]], src_lab(R$source[cj[!nmok & cd <= r_eff]]), as.integer(cd[!nmok & cd <= r_eff])))
      a <- am[reg$tier[am] == tier]; hits <- c(hits, if (length(a)) sprintf("%s [%s] (address match)", reg$name[a], src_lab(reg$source[a])))
      np_j <- sort(npm[reg$tier[npm] == tier]); hits <- c(hits, if (length(np_j)) sprintf("%s [%s] (name match in the same town; record has no map point)", reg$name[np_j], src_lab(reg$source[np_j])))
      a <- c(a, np_j)
      nb <- if (tier == "cleanup") near_b[[k]] else list(j = integer(), m = numeric())
      if (tier == "cleanup" && length(inside[[k]])) hits <- c(hits, sprintf("%s [%s] (inside site boundary)", PG$name[inside[[k]]], sub("CDPHE_", "CDPHE ", PG$source[inside[[k]]])))
      if (length(nb$j)) hits <- c(hits, sprintf("%s [%s]; %d m from site boundary", PG$name[nb$j], sub("CDPHE_", "CDPHE ", PG$source[nb$j]), as.integer(nb$m)))
      if (any(nmok) || length(a)) basis <- c(basis, "entity")
      if (tier == "cleanup" && length(inside[[k]])) basis <- c(basis, "boundary")
      if (any(!nmok & cd <= r_eff) || length(nb$j)) basis <- c(basis, "prox")
      # per-tier evidence for R/known_hidden_sensitivity.R (same as pipeline/build_sites.py): strongest basis in this tier and the
      # distance to the nearest differently named record inside the tier's radius (a boundary within 40 m counts at its distance)
      po <- c(cd[!nmok & cd <= r_eff], nb$m)
      rec[[paste0(tier, "_basis")]] <- if (any(nmok) || length(a)) "entity" else if (tier == "cleanup" && length(inside[[k]])) "boundary" else if (length(po)) "prox" else ""
      rec[[paste0(tier, "_prox_m")]] <- if (length(po)) round(min(po)) else NA_real_
      rec[[paste0(tier, "_match")]] <- substr(paste(unique(hits), collapse = " | "), 1, 400)
      rec[[paste0(tier, "_nearest_m")]] <- if (length(cj)) round(cd[1]) else NA_real_
    }
    # what the match rests on, strongest first; 'nearby record only' = a differently named record within the radius and nothing else
    rec$match_basis <- match_basis(basis)
    res[[k]] <- rec
  }
  M <- rbindlist(res)
  S <- cbind(S[, !c("names_n", "addresses")], M)
  S$radar_status <- fcase(S$cleanup_match != "", "1 Cleanup / contamination list", S$tri_match != "", "2 TRI reporter",
                          S$rcra_handler_match != "", "3 RCRA hazardous-waste handler", S$solid_waste_match != "", "4 Solid waste facility",
                          S$other_epa_match != "", "5 Other EPA permit only", default = "6 Not on any list")
  S$confidence <- fifelse(S$geo_level == "address" & S$industry_evidence == "printed", "high",
                  fifelse(S$geo_level == "address" | S$industry_evidence == "printed", "medium", "low"))
  S$radar <- sub("^\\d ", "", S$radar_status)
  fwrite(S, "work/inv/sites_R.csv")
  fwrite(S[fe_hazard | ext_hazard], "work/inv/sites_app_R.csv")      # same rows as app/data/sites.csv
  fwrite(df[, .(geo_key, year, name, estab_id, site_id, lat, lon, geo_level, fe_hazard, ext_hazard)], "work/inv/records_sites_R.csv")
  H <- S[fe_hazard == TRUE]
  fwrite(H[, .N, by = radar_status][order(radar_status)], "work/inv/sites_R_summary.csv")
  cat("located records", sum(df$located), "of", nrow(df), "\nsites", nrow(S), "F&E hazardous sites", nrow(H), "\n")
  print(H[, .N, by = radar_status][order(radar_status)])
  print(dcast(H[, .N, by = .(radar_status, match_basis)], radar_status ~ match_basis, value.var = "N", fill = 0))
}
