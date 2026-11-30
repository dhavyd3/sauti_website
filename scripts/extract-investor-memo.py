"""Copy the country data and the model inputs out of the investor memo HTML into a TypeScript module."""
import re
import sys

src, out = sys.argv[1], sys.argv[2]
html = open(src, encoding="utf-8").read()

country_data = re.search(r"var D=\[\s*(.*?)\]\.map\(", html, re.S)
if not country_data:
    country_data = re.search(r"return\s*\[\s*(.*?)\]\s*\.map\(function\(r\)", html, re.S)
if not country_data:
    raise ValueError("could not find the country rows in the investor memo")
d = country_data.group(1).strip()

param_data = re.search(r"var P=\{\s*(.*?)\n\};", html, re.S)
if param_data:
    p_lines = [line.strip().rstrip(",") for line in param_data.group(1).splitlines() if line.strip()]
else:
    params_at = html.find("Model inputs:")
    params_end = html.find("\n};", params_at)
    if params_at < 0 or params_end < 0:
        raise ValueError("could not find the model inputs in the investor memo")
    param_block = html[params_at:params_end]
    entries = re.findall(r"^\s*([A-Za-z_$][\w$]*):(\[[^\n]*\])\s*,?$", param_block, re.M)
    p_lines = [key + ":" + value for key, value in entries]
    if not p_lines:
        raise ValueError("could not parse the model inputs in the investor memo")

conflict_array = re.search(r"var\s+CONFLICT\s*=\s*\[([^\]]*)\]", html)
if conflict_array:
    isos = re.findall(r"[\"']([A-Z]{3})[\"']", conflict_array.group(1))
else:
    conflict_object = re.search(r"var\s+CONFLICT\s*=\s*\{(.*?)\};", html, re.S)
    if not conflict_object:
        raise ValueError("could not find the conflict-country list in the investor memo")
    isos = re.findall(r"([A-Z]{3}):1", conflict_object.group(1))

# The original memo leaves gaps in its source numbers; the website numbers its
# Sources list consecutively. Normalize citation numbers in generated notes.
source_numbers = {6: 5, 7: 6, 8: 7, 9: 8, 10: 9, 11: 10, 14: 11, 15: 12, 16: 13, 17: 14}
p_lines = [
    re.sub(r"\[(\d+)\]", lambda m: "[" + str(source_numbers.get(int(m.group(1)), int(m.group(1)))) + "]", line)
    for line in p_lines
]

rows = re.findall(r"\[[^\[\]]*\]", d)

ts = []
ts.append("/* Generated from the investor memo (index.html, November 2026). Do not edit by hand: */")
ts.append("/* change the memo, then regenerate, so the numbers stay identical to the source. */")
ts.append("")
ts.append("/** iso, name, population (M), birth rate per 1,000, life expectancy, GDP per capita (USD), road deaths per 100k, maternal deaths per 100k births, mobile subscriptions per 100, health insurance coverage (%) */")
ts.append("export type CountryRow = [string, string, number, number, number, number | null, number, number, number, number | null];")
ts.append("")
ts.append("export const COUNTRY_ROWS: CountryRow[] = [")
for r in rows:
    ts.append("  " + r + ",")
ts.append("];")
ts.append("")
ts.append("/** Countries where operating is impractical today (active conflict or sanctions). */")
ts.append("export const CONFLICT_ISOS = [" + ", ".join('"%s"' % i for i in isos) + "];")
ts.append("")
ts.append("/** label, default, min, max, step, kind (d = data, m = market, a = assumption), unit, note */")
ts.append('export type ParamRow = [string, number, number, number, number, "d" | "m" | "a", string, string];')
ts.append("")
ts.append("export const PARAM_ROWS = {")
for line in p_lines:
    key, rest = line.split(":", 1)
    ts.append("  " + key + ": " + rest + " as ParamRow,")
ts.append("};")
ts.append("")
ts.append("export type ParamKey = keyof typeof PARAM_ROWS;")
ts.append("")

open(out, "w", encoding="utf-8", newline="\n").write("\n".join(ts))
print(len(rows), "countries,", len(p_lines), "inputs,", len(isos), "conflict")
