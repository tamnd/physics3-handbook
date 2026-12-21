/* M1, chapter 12, fig:conic-family. The orbits r = p/(1 + e cos theta) with the focus F at the origin, the periapsis
   to the right and p = 1, as conic() of figs/M1/_m1_12.py, in the box -5.25 < x < 1.3, -2.1 < y < 2.1 of
   figs/M1/m1-12-conic-family.py, 52 px for p. The five orbits of the still picture (e = 0, 0.5, 0.8, 1 and 1.5) are
   thin; the reader's orbit is in colour. Every orbit passes through the two points at the distance p above and below
   F. At the start value e = 0.5 the orbit in colour is the first ellipse of the still picture. */
phbFigure("conic-family", (function () {
  var W = 350, TOP = 24, H = TOP + 226, S = 52, FX = 5.35 * S, FY = TOP + 113;   // the legend in a band above TOP
  var STILL = [0, 0.5, 0.8, 1, 1.5];
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // the orbit as polylines below the band of the legend, out to r = 14 for the open ones
  function conic(e, cls) {
    var lim = e < 1 ? Math.PI : Math.min(Math.acos(-1 / e) - 1e-4, Math.acos(Math.max(-1, (1 / 14 - 1) / e)));
    var runs = [[]];
    for (var i = 0; i <= 1200; i++) {
      var th = -lim + 2 * lim * i / 1200, r = 1 / (1 + e * Math.cos(th)), y = FY - S * r * Math.sin(th);
      if (y >= TOP) { runs[runs.length - 1].push(f(FX + S * r * Math.cos(th)) + "," + f(y)); }
      else if (runs[runs.length - 1].length) { runs.push([]); }
    }
    return runs.filter(function (p) { return p.length > 1; }).map(function (p) {
      return '<polyline class="' + cls + '" points="' + p.join(" ") + '"/>';
    }).join("");
  }
  var THIN = STILL.map(function (e) { return conic(e, "muted"); }).join("");

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = v.e, m = { e: e, rp: 1 / (1 + e), ra: e < 1 ? 1 / (1 - e) : null, th: null };
      if (e === 0) { m.say = "circle"; } else if (e < 1) { m.say = "ellipse"; } else if (Math.abs(e - 1) < 1e-9) {
        m.say = "parabola";
      } else { m.say = "hyperbola"; m.th = Math.acos(-1 / e) * 180 / Math.PI; }
      return m;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(THIN, conic(v.e, "path"));
      out.push('<line class="ref" x1="' + f(FX) + '" y1="' + f(FY) + '" x2="' + f(FX) + '" y2="' + f(FY - S) + '"/>');
      out.push('<circle class="dot" cx="' + f(FX) + '" cy="' + f(FY - S) + '" r="2.4"/>');
      out.push('<circle class="dot" cx="' + f(FX) + '" cy="' + f(FY + S) + '" r="2.4"/>');
      out.push(tx("lab", FX - 5, FY - S / 2 + 4, it("p"), "end"));
      out.push('<circle class="dot" cx="' + f(FX) + '" cy="' + f(FY) + '" r="3.2"/>');
      out.push(tx("lab", FX - 5, FY + 14, "F", "end"));
      out.push('<circle class="dot-a" cx="' + f(FX + S * m.rp) + '" cy="' + f(FY) + '" r="3"/>');
      out.push('<line class="grid" x1="0" y1="' + TOP + '" x2="' + W + '" y2="' + TOP + '"/>');
      out.push(tx("num", 8, 16, vi ? "đường mảnh: " + it("e") + " = 0; 0,5; 0,8; 1; 1,5"
        : "thin: " + it("e") + " = 0, 0.5, 0.8, 1, 1.5", "start"));
      out.push(tx("lab a", W - 8, 16, it("e") + " = " + t.num(v.e, 2), "end"));
      return out.join("");
    },
  };
})());
