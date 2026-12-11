# -*- coding: utf-8 -*-
"""Kiểm các câu trích MỚI của site (không có trong sổ cái cũ): câu gốc phải nằm đúng trang PDF / bản chữ web.
Chạy: python3 verify_claims.py   (cần pdftotext và thư mục nguồn ở cạnh repo: ../../../../Starlink-Literature và Starlink-Literature-bo-sung)"""
import html, pathlib, re, subprocess, sys, unicodedata
HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE.parents[2]                                   # thư mục môn học chứa Starlink-Literature
DIRS = [BASE / "Starlink-Literature", BASE / "Starlink-Literature-bo-sung"]
CLAIMS = [   # (nguồn, tiền tố tệp, trang PDF, câu gốc ngắn, nơi dùng)
 ("S31", "S31_", 4, "there are 35–44 satellites in the field of view", "M05 slide 8"),
 ("S31", "S31_", 4, "the global scheduler picked 80% of satellites", "M05 slide 8, ví dụ 3"),
 ("S31", "S31_", 4, "median angle of elevation of selected satellites", "M05 slide 8"),
 ("S31", "S31_", 5, "opts for the sunlit satellites 72.3% of the time", "M05, M08"),
 ("S34", "S34_", 94, "as the LEO satellite passes by", "M12 slide 3"),
 ("S34", "S34_", 16, "ISL may operate in RF frequency or optical bands", "M07"),
 ("S35", "S35_", 34, "1932.24", "M12 ví dụ 1"),
 ("S35", "S35_", 34, "2329.01", "M12 ví dụ 1"),
 ("S35", "S35_", 11, "Highly Elliptical Orbiting (HEO) satellites", "M12 slide 2"),
 ("S35", "S35_", 11, "typically at an altitude between 500 km to 2000 km", "M12, thuật ngữ"),
 ("S35", "S35_", 42, "Doppler shift due to satellite movement is much higher", "M06, M12"),
 ("S35", "S35_", 28, "544.751", "M02 ví dụ 3"),
 ("S28", "S28_", None, "approximately 650 V1 Mobile satell", "M12 slide 4"),
 ("S36", "S36_", 5, "32.4 + 20 log10 f + 20 log10 d", "M04"),
 ("S37", "S37_", 6, "0.02386", "M04 ví dụ 3"),
 ("S33", "S33_", 139, "Fraction of Orbit Spent in Sunlight/Eclipse", "M08"),
 ("S29", "S29_", 12, "Assum- ing 22% solar panel efficiency", "M08 ví dụ 1"),
 ("S30", "S30_", 3, "each 4.1 x 12.8 m", "M08 ví dụ 1"),
 ("S63", "S63_", 4, "The delay*bandwidth product (DBP) defines the amount of data", "M15 công thức, ví dụ 2"),
 ("S63", "S63_", 4, "TCP uses all packet drops as", "M15 slide 7"),
 ("S63", "S63_", 9, "Slow start begins by initializing cwnd to 1 segment", "M15 ví dụ 3"),
 ("S63", "S63_", 9, "received during slow start, the value of cwnd is increased by 1", "M15 ví dụ 3"),
 ("S63", "S63_", 9, "this leads to an idle time of", "M15 slide 6"),
 ("S63", "S63_", 12, "throughput = window size / RTT", "M15 công thức, slide 5"),
 ("S63", "S63_", 12, "65,535 bytes / 560 ms = 117,027 bytes/second", "M15 ví dụ 1"),
 ("S63", "S63_", 12, "The window scaling options outlined in [JBB92] should be", "M15 slide 5"),
 ("S59", "S59_", None, "have been removed from the operational shell", "M16 slide 8"),
 ("S59", "S59_", None, "may nevertheless be providing operational service", "M16 slide 8"),
]
norm = lambda s: re.sub(r"[^0-9a-z]", "", unicodedata.normalize("NFKC", s).lower())
bad = 0
for src, pref, page, quote, where in CLAIMS:
    f = next((x for d in DIRS if d.exists() for x in sorted(d.glob(pref + "*")) if x.suffix in (".pdf", ".htm", ".html", ".txt")), None)
    if not f: print("KHÔNG CÓ TỆP", src); bad += 1; continue
    if f.suffix == ".txt":                                   # RFC: trang ngăn bằng ký tự \f, trùng nhãn [Page n]
        pages = f.read_text(encoding="utf-8", errors="ignore").split("\f")
        ok = norm(quote) in norm(pages[page - 1] if page else "".join(pages))
    elif f.suffix in (".htm", ".html"):
        t = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<(script|style).*?</\1>", " ", f.read_text(encoding="utf-8", errors="ignore")))); ok = norm(quote) in norm(t)
    else:
        ok = False
        for extra in ([], ["-layout"], ["-raw"]):
            tx = subprocess.run(["pdftotext", *extra, "-f", str(page), "-l", str(page), str(f), "-"], capture_output=True, text=True).stdout
            if norm(quote) in norm(tx): ok = True; break
    print(("ĐẠT " if ok else "LỖI ") + f"{src} tr.{page}: {quote[:60]!r} ({where})"); bad += (not ok)
print(f"{len(CLAIMS)} câu trích, {bad} lỗi"); sys.exit(1 if bad else 0)
