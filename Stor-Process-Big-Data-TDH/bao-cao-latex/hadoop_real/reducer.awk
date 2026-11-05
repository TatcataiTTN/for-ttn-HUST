BEGIN { FS = "\t" }
{ if ($1 == prev) { s += $2 } else { if (NR > 1) print prev "\t" s; prev = $1; s = $2 } }
END { if (NR > 0) print prev "\t" s }
