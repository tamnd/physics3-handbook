/* T1, chapter 10, fig:fre-minimum. 0.010 mol of an ideal gas in a cylinder of 10 cm^2 under a block of the mass m and
   air at 101.325 kPa. Left: the cylinder, with a dashed line at the height where F is lowest and an arrow that shows
   where the piston goes. Right: U, -T S and F against the height, with the three values at the height h marked. At
   25 °C and 2.3 kg the curves are those of the still picture, figs/T1/t1-10-minimum.py. */
phbFigure("fre-minimum", (function () {
  var R = 8.314462618, N = 0.010, A = 10e-4, PAIR = 101325, G = 9.81;
  var W = 380, H = 236, X0 = 158, X1 = 364, Y0 = 206, Y1 = 24, LO = -40, HI = 80;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function rc(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function force(v) { return (PAIR + v.m * G / A) * A; }
  function nrt(v) { return N * R * (v.q + 273.15); }
  function energy(v, h) { return force(v) * h / 100; }
  function term(v, h) { return -nrt(v) * Math.log(h / 20); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h0 = 100 * nrt(v) / force(v), U = energy(v, v.h), ts = term(v, v.h);
      return { U: U, ts: ts, F: U + ts, h0: h0, say: Math.abs(v.h - h0) < 0.35 ? "rest" : v.h < h0 ? "low" : "high" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [rc("bg", 0, 0, W, H)];
      function sx(h) { return X0 + (X1 - X0) * h / 40; }
      function sy(e) { return Y0 - (Y0 - Y1) * (e - LO) / (HI - LO); }
      // the cylinder: 3.4 units for a centimetre
      var cx = 22, cw = 58, base = 206, top = base - 3.4 * v.h, rest = base - 3.4 * Math.min(m.h0, 46);
      var side = 12 + 26 * Math.sqrt(v.m / 10), mid = cx + cw / 2;
      out.push(rc("fill-soft", cx, top, cw, base - top));
      out.push(ln("ref", cx - 10, rest, cx + cw + 10, rest));
      out.push(rc("fill-ink", cx + 1, top - 6, cw - 2, 6));
      if (v.m > 0.05) out.push(rc("ground", mid - side / 2, top - 6 - side, side, side));
      out.push(ln("line", cx, 44, cx, base), ln("line", cx + cw, 44, cx + cw, base), ln("line", cx, base, cx + cw, base));
      out.push(tx("lab", mid, base - 8, vi ? "khí" : "gas"));
      if (m.say !== "rest") {
        var s = m.say === "low" ? -1 : 1, ya = top - 3 + s * 6, len = 24, xa = cx + cw + 16;
        out.push(ln("path", xa, ya, xa, ya + s * len), ln("path", xa, ya + s * len, xa - 4, ya + s * (len - 5)),
          ln("path", xa, ya + s * len, xa + 4, ya + s * (len - 5)));
      }
      // the graph
      [-40, 0, 40, 80].forEach(function (e) {
        out.push(ln("grid", X0, sy(e), X1, sy(e)), tx("num", X0 - 5, sy(e) + 3.5, t.num(e, 0), "end"));
      });
      [0, 10, 20, 30, 40].forEach(function (h) {
        out.push(ln("tick", sx(h), Y0, sx(h), Y0 + 4), tx("num", sx(h), Y0 + 15, t.num(h, 0)));
      });
      out.push(ln("axis", X0, Y0, X1 + 6, Y0), ln("axis", X0, Y0, X0, Y1 - 8));
      out.push(tx("lab", X0 - 18, 11, vi ? "năng lượng (J)" : "energy (J)", "start"));
      out.push(tx("lab", X1 + 4, Y0 + 27, it("h") + " (cm)", "end"));
      out.push(ln("ref", sx(v.h), Y0, sx(v.h), Y1));
      function curve(c, g, name, at, dx, dy, cls) {
        var d = "", pen = false;
        for (var h = 1; h <= 40.001; h += 0.5) {
          var e = g(v, h);
          if (e > HI || e < LO) { pen = false; continue; }
          d += (pen ? "L" : "M") + f(sx(h)) + " " + f(sy(e));
          pen = true;
        }
        out.push('<path class="' + c + '" d="' + d + '"/>');
        var ea = g(v, at);
        if (ea < HI && ea > LO) out.push(tx("lab" + (cls || ""), sx(at) + dx, sy(ea) + dy, name));
      }
      curve("line", energy, it("U"), 35, -6, -9);
      curve("alt", term, "−" + it("TS"), 34, 0, 15);
      curve("path", function (w, h) { return energy(w, h) + term(w, h); }, it("F"), 5, 9, -3, " a");
      [[m.U, "dot"], [m.ts, "dot"], [m.F, "dot-a"]].forEach(function (p) {
        if (p[0] <= HI && p[0] >= LO) {
          out.push('<circle class="' + p[1] + '" cx="' + f(sx(v.h)) + '" cy="' + f(sy(p[0])) + '" r="' +
            (p[1] === "dot" ? 2.6 : 4) + '"/>');
        }
      });
      return out.join("");
    },
  };
})());
