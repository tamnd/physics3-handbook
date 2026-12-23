/* S14, chapter 12, fig:spr-wire (sec:spr-materials; ex:spr-steel-wire). A uniform wire of length L (with no load)
   and diameter d hangs from a ceiling, and a load pulls its lower end with the force F. The cross-section has the
   area A = pi (d/2)^2, the stress is F/A, the strain is the stress divided by Young's modulus E of the material, and
   the extension is Delta L = F L / (E A) (eq:spr-stretch). E is taken from the table of the section (MODULI of
   figs/S14/_s14_12b.py). The reader sets L, d, the material and F.
   As the still figs/S14/s14-12-wire.py: the ceiling, the wire, a dashed line at its lower end with no load, a double
   arrow for L, a double arrow for Delta L, the force F from the lower end, and the cross-section as a circle to the
   right, joined to the wire by two thin lines. The length is drawn to scale (S px for each metre); the extension is
   drawn M times larger, with M the largest of 1, 2, 5, 10, 20, ... that keeps it under DMAX px, and the figure states
   M. Marks beside the extension arrow are a magnified scale. A strain above BIG, twice the strain 0.001 at which the
   straight part ends for most materials, is flagged as a rough value. A stress above the breaking stress of the
   strongest steels, 2.0e9 Pa (W_BREAK of the helper), breaks the wire of any material of the table. */
phbFigure("spr-wire", (function () {
  var MODULI = [200, 110, 70, 16, 5, 1];                          // GPa: steel, copper, aluminium, bone, nylon, tendon
  var NAMES = [["steel", "thép"], ["copper", "đồng"], ["aluminium", "nhôm"], ["bone, pulled", "xương, khi kéo"],
    ["nylon", "ni lông"], ["tendon", "gân"]];
  var BREAK = 2.0e9, BIG = 0.002;                                 // Pa; twice the strain 0.001 of the section
  var W = 520, H = 340;
  var S = 50, TOP = 34, WX = 150, DMAX = 60, XC = 340, YC = 100;   // px for each metre, the ceiling, the wire, the circle
  var WORDS = {
    sec: ["cross-section", "tiết diện"],
    scale: ["ΔL drawn to scale", "ΔL vẽ đúng tỉ lệ"],
    times: ["ΔL drawn {M} times larger", "ΔL vẽ phóng to {M} lần"],
    long: ["ΔL too long to draw to scale", "ΔL quá dài, không vẽ đúng tỉ lệ"],
    marks: ["marks every {u} mm", "vạch chia cách nhau {u} mm"],
    breaks: ["breaks", "đứt"]
  };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function tri(c, x, y, dir) {      // an arrow head with its tip at (x, y), pointing down (dir 1) or up (dir -1)
    return '<polygon class="' + c + '" points="' + f(x) + "," + f(y) + " " + f(x - 2.6) + "," + f(y - 5.5 * dir) + " " +
      f(x + 2.6) + "," + f(y - 5.5 * dir) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function dim(out, x, y1, y2) {    // a double arrow from y1 down to y2
    out.push(ln("line", x, y1, x, y2, ' style="stroke-width:0.8"'));
    if (y2 - y1 >= 12) out.push(tri("fill-ink", x, y1, -1), tri("fill-ink", x, y2, 1));
    out.push(ln("tick", x - 3, y1, x + 3, y1, ' style="stroke-width:0.7"'), ln("tick", x - 3, y2, x + 3, y2, ' style="stroke-width:0.7"'));
  }
  function sig(x) {                 // digits for three significant figures
    if (!(x > 0)) return 0;
    return Math.max(0, Math.min(8, 2 - Math.floor(Math.log(x) / Math.LN10 + 1e-9)));
  }
  var STEPS = [];                   // 1, 2, 5, 10, 20, 50, ...
  for (var e = -6; e <= 7; e++) [1, 2, 5].forEach(function (c) { STEPS.push(c * Math.pow(10, e)); });

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var mat = Math.round(v.mat), E = MODULI[mat], Epa = E * 1e9, L = v.L, d = v.d, F = v.F;
      var r = d / 2000, A = Math.PI * r * r, sigma = F / A, strain = sigma / Epa, dlm = F * L / (Epa * A);
      var say = F === 0 ? "none" : sigma > BREAK ? "breaks" : strain > BIG ? "big" : "rule";
      return { mat: mat, E: E, L: L, d: d, F: F, Am2: A, A: A * 1e6, sigma: sigma, stress: sigma / 1e6,
        strain: strain, dlm: dlm, dl: 1000 * dlm, k: Epa * A / L, brk: BREAK / 1e6, broken: sigma > BREAK, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, y0 = TOP + S * m.L, ww = 2 + 2.4 * m.d;
      // the magnification: the largest step that keeps the drawn extension under DMAX px
      var M = 1, px = S * m.dlm, long = false;
      if (px > DMAX) { long = true; px = DMAX; }
      else if (px > 0) { STEPS.forEach(function (s) { if (s >= 1 && s * S * m.dlm <= DMAX) M = s; }); px = M * S * m.dlm; }
      var yb = y0 + px;
      // the ceiling
      out.push(ln("line", WX - 42, TOP, WX + 42, TOP, ' style="stroke-width:1.3"'));
      for (k = WX - 38; k <= WX + 42; k += 9) out.push(ln("muted", k, TOP, k - 6, TOP - 8, ' style="stroke-width:0.7"'));
      // the wire, broken past the breaking stress
      if (m.broken) {
        var yg = TOP + 0.7 * (yb - TOP);
        out.push(rect("ground", WX - ww / 2, TOP, ww, yg - 4 - TOP), rect("ground", WX - ww / 2, yg + 4, ww, yb - yg - 4));
        out.push(tx("lab a", WX - 10, yg + 4, WORDS.breaks[vi], "end"));
      } else {
        out.push(rect("ground", WX - ww / 2, TOP, ww, yb - TOP));
      }
      // the lower end with no load, and the length L
      out.push(ln("ref", WX - 30, y0, WX + 40, y0));
      dim(out, WX - 50, TOP, y0);
      out.push(tx("lab", WX - 56, (TOP + y0) / 2 + 4, it("L") + " = " + t.num(m.L, 1) + " m", "end"));
      // the extension, magnified, with the marks of the magnified scale
      var DX = WX + 24, u = null;
      if (px >= 1.5 && !m.broken) {
        dim(out, DX, y0, yb);
        out.push(tx("lab", DX + 8, (y0 + yb) / 2 + 4, "Δ" + it("L"), "start"));
        if (!long) {
          for (k = 0; k < STEPS.length; k++) if (STEPS[k] * M * S / 1000 >= 6) { u = STEPS[k]; break; }
          var gap = u * M * S / 1000;
          for (k = 0; y0 + k * gap <= yb + 0.5; k++) out.push(ln("tick", DX - 5, y0 + k * gap, DX, y0 + k * gap, ' style="stroke-width:0.7"'));
        }
      }
      // the force on the lower end
      if (m.F > 0) {
        var fl = 8 + 0.3 * m.F;
        out.push(ln("force", WX, yb + 1, WX, yb + fl - 4), tri("fill-a", WX, yb + fl + 1, 1));
        out.push(tx("lab a", WX + 8, yb + fl / 2 + 6, it("F") + " = " + t.num(m.F, 0) + " N", "start"));
      }
      // the material, and the cross-section
      out.push(tx("lab", XC, 42, NAMES[m.mat][vi] + ", " + it("E") + " = " + t.num(m.E, 0) + " GPa"));
      var rc = 12 * m.d, yt = TOP + 12;
      out.push(ln("muted", WX + ww / 2, yt - 1.5, XC, YC - rc, ' style="stroke-width:0.6"'));
      out.push(ln("muted", WX + ww / 2, yt + 1.5, XC, YC + rc, ' style="stroke-width:0.6"'));
      out.push('<circle class="ground" cx="' + f(XC) + '" cy="' + f(YC) + '" r="' + f(rc) + '"/>');
      out.push(rc >= 9 ? tx("lab", XC, YC + 4, it("A")) : tx("lab", XC + rc + 5, YC + 4, it("A"), "start"));
      out.push(tx("lab", XC, YC + 40, WORDS.sec[vi]));
      out.push(tx("lab", XC, YC + 56, it("d") + " = " + t.num(m.d, 2) + " mm"));
      // the extension in numbers, and how it is drawn
      if (!m.broken) out.push(tx("lab a", XC, 204, "Δ" + it("L") + " = " + t.num(m.dl, sig(m.dl)) + " mm"));
      if (px >= 1.5 && !m.broken) {
        var how = long ? WORDS.long[vi] : M === 1 ? WORDS.scale[vi] : WORDS.times[vi].replace("{M}", t.num(M, 0));
        out.push(tx("lab", XC, 222, how));
        if (u !== null) out.push(tx("lab", XC, 240, WORDS.marks[vi].replace("{u}", t.num(u, Math.max(0, -Math.floor(Math.log(u) / Math.LN10 + 1e-9))))));
      }
      return out.join("");
    }
  };
})());
