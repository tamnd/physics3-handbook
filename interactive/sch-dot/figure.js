/* Q1, chapter 13, fig:sch-dot-fit. A dot of cadmium selenide of diameter D in nm, from 2.1 to 6.9 (the fit holds
   for peaks from 470 to 640 nm). The model gives lyu, the first absorption peak from the fit of Yu and co-workers,
   eq:sch-yu, solved for lambda by halving the interval 470 to 640 nm sixty times; lbr, the peak of the sphere model
   of Brus, E = Eg + hbar^2 pi^2/(2 R^2 m_e) (1/0.13 + 1/0.45) - 1.786 e^2/(4 pi eps0 eps_r R) with R = D/2,
   Eg = 1.74 eV and eps_r = 10.6, lambda = hc/E; and dE = hc/lyu - Eg in eV, the energy of the peak above the gap.
   The sentence is close when the two peaks differ by at most 5 percent, else miss. The constants are those of
   fig:sch-dot-fit: h = 6.62607015e-34 J s, m_e = 9.1093837015e-31 kg, e^2/(4 pi eps0) = 8.9875517923e9 e^2 in SI. */
phbFigure("sch-dot", (function () {
  var H0 = 6.62607015e-34, ME = 9.1093837015e-31, EV = 1.602176634e-19, C = 299792458.0, KE = 8.9875517923e9;
  var HB = H0 / (2 * Math.PI), EG = 1.74;
  var W = 440, H = 240, X0 = 50, X1 = 290, YT = 30, YB = 195;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function sup(s) { return '<tspan class="sup" dy="-5">' + s + '</tspan><tspan dy="5">\u200b</tspan>'; }
  function poly(c, pts) { return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>'; }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function dot(c, x, y) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="3.5"/>'; }
  function neg(s) { return s.replace("-", "\u2212"); }
  function PX(d) { return X0 + (d - 1.6) / 5.8 * (X1 - X0); }
  function PY(l) { return YB - (l - 200) / 550 * (YB - YT); }
  function yu(l) { return 1.6122e-9 * l * l * l * l - 2.6575e-6 * l * l * l + 1.6242e-3 * l * l - 0.4277 * l + 41.57; }
  function brus(D) {
    var R = D / 2 * 1e-9;
    var E = EG + HB * HB * Math.PI * Math.PI / (2 * R * R * ME) * (1 / 0.13 + 1 / 0.45) / EV - 1.786 * KE * EV / (10.6 * R);
    return H0 * C / (E * EV) * 1e9;
  }
  function peak(D) {
    var lo = 470, hi = 640, i, mid;
    for (i = 0; i < 60; i += 1) {
      mid = (lo + hi) / 2;
      if (yu(mid) < D) lo = mid; else hi = mid;
    }
    return (lo + hi) / 2;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var lyu = peak(v.D), lbr = brus(v.D);
      return { lyu: lyu, lbr: lbr, dE: H0 * C / (lyu * 1e-9 * EV) - EG,
        say: Math.abs(lbr - lyu) <= 0.05 * lyu ? "close" : "miss" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], x0 = 305, pts = [], i, l, d;
      var edge = H0 * C / (EG * EV) * 1e9;
      out.push(ln("axis", X0, YB, X1 + 8, YB), ln("axis", X0, YB, X0, YT - 10));
      [2, 3, 4, 5, 6, 7].forEach(function (x) {
        out.push(ln("tick", PX(x), YB, PX(x), YB + 4), tx("num", PX(x), YB + 16, t.num(x, 0)));
      });
      [200, 300, 400, 500, 600, 700].forEach(function (y) {
        out.push(ln("tick", X0 - 4, PY(y), X0, PY(y)), tx("num", X0 - 7, PY(y) + 3.5, t.num(y, 0), "end"));
      });
      out.push(tx("num", X1 - 22, YB + 30, it("D") + " (nm)", "start"));
      out.push(tx("num", X0 + 6, YT - 12, it("λ") + " (nm)", "start"));
      out.push(ln("ref", X0, PY(edge), X1, PY(edge)));
      out.push(ln("muted", PX(v.D), YB, PX(v.D), PY(m.lyu) - 12));
      for (l = 470; l <= 640; l += 2) pts.push(f(PX(yu(l))) + "," + f(PY(l)));
      out.push(poly("path", pts));
      pts = [];
      for (i = 0; i <= 120; i += 1) {
        d = 2.1 + (yu(640) - 2.1) * i / 120;
        pts.push(f(PX(d)) + "," + f(PY(brus(d))));
      }
      out.push(poly("alt", pts));
      out.push(dot("dot-a", PX(v.D), PY(m.lyu)), dot("dot", PX(v.D), PY(m.lbr)));
      out.push(tx("lab", X1, PY(edge) - 5, "713 nm", "end"));
      out.push(tx("lab a", x0, 60, it("D") + " = " + t.num(v.D, 2) + " nm", "start"));
      out.push(tx("lab a", x0, 85, "Yu: " + t.num(m.lyu, 0) + " nm", "start"));
      out.push(tx("lab", x0, 110, "Brus: " + t.num(m.lbr, 0) + " nm", "start"));
      return out.join("");
    },
  };
})());
