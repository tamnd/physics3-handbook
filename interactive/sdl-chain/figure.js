/* T1, chapter 7, fig:sdl-chain. A chain of reversible engines below a reservoir at 400 K. The first engine takes
   100 J, and each engine gives out the same work w. The heat at each reservoir is in proportion to its temperature,
   Q = (100 J/400 K) T, so each step of the chain is T_h w/Q_h = 4w kelvins (eq:sdl-thermodynamic-temperature). An
   engine can follow only while its cold reservoir lies above 0 K: the chain holds ceil(100/w) - 1 engines. When w
   divides 100 J, the next engine would need a reservoir at 0 K; otherwise the last reservoir holds less than w. At the
   start value, w = 20 J, the chain is that of the still picture figs/T1/t1-07-chain.py: 320, 240, 160 and 80 K. */
phbFigure("sdl-chain", (function () {
  var W = 380, H = 232, X0 = 150, BW = 150, TOP = 14, BOT = 214, S = 0.18;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts) {
    return '<polygon class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"/>';
  }
  // a broad arrow of width w along y from (x, y0) to (x, y1), up or down, with a head of length h
  function vband(c, x, y0, y1, w) {
    var s = y1 > y0 ? 1 : -1, h = Math.min(10, 0.4 * Math.abs(y1 - y0)), e = w / 2 + 4, yb = y1 - s * h;
    return poly(c, [[x - w / 2, y0], [x + w / 2, y0], [x + w / 2, yb], [x + e, yb], [x, y1], [x - e, yb],
      [x - w / 2, yb]]);
  }
  // a broad arrow of width w along x from (x0, y) to (x1, y), left or right
  function hband(c, x0, x1, y, w) {
    var s = x1 > x0 ? 1 : -1, h = Math.min(10, 0.4 * Math.abs(x1 - x0)), e = w / 2 + 4, xb = x1 - s * h;
    return poly(c, [[x0, y - w / 2], [xb, y - w / 2], [xb, y - e], [x1, y], [xb, y + e], [xb, y + w / 2],
      [x0, y + w / 2]]);
  }
  function y(T) { return BOT - (BOT - TOP) * T / 400; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.ceil(100 / v.w) - 1, tlast = 400 - 4 * v.w * n;
      return { step: 4 * v.w, n: n, tlast: tlast, qlast: tlast / 4, say: tlast / 4 === v.w ? "zero" : "short" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, T, T2, ys, ye, ym;
      // the scale of temperature at the left
      out.push('<line class="axis" x1="40" y1="' + y(0) + '" x2="40" y2="' + (y(400) - 4) + '"/>');
      for (T = 0; T <= 400; T += 100) {
        out.push('<line class="tick" x1="36" y1="' + y(T) + '" x2="40" y2="' + y(T) + '"/>');
        out.push(tx("num", 32, y(T) + 3, String(T), "end"));
      }
      out.push(tx("lab", 44, TOP - 2, it("T") + " (K)", "start"));
      // the reservoirs, the engines between them and their bands
      for (k = 0; k <= m.n; k++) {
        T = 400 - 4 * v.w * k;
        out.push('<rect class="' + (k === 0 ? "soft" : "body") + '" x="' + (X0 - BW / 2) + '" y="' + f(y(T) - 3) +
          '" width="' + BW + '" height="6"/>');
        out.push(tx("lab", X0 + BW / 2 + 6, y(T) + 4, t.num(T, 0) + " K", "start"));
        if (k < m.n) {
          T2 = T - 4 * v.w;
          ys = y(T) + 3; ye = y(T2) - 3; ym = (ys + ye) / 2;
          out.push(vband("fill-grid", X0, ys, ye, S * T / 4));
          out.push(hband("fill-a", X0 + 4, X0 + 40, ym, S * v.w));
          out.push('<circle class="body" cx="' + X0 + '" cy="' + f(ym) + '" r="' + Math.min(7, (ye - ys) / 2 - 1) + '"/>');
        }
      }
      // the bottom: the scale ends at 0 K
      out.push('<line class="ref" x1="' + (X0 - BW / 2) + '" y1="' + y(0) + '" x2="' + (X0 + BW / 2) + '" y2="' + y(0) + '"/>');
      out.push(tx("lab", X0 + BW / 2 + 6, y(0) + 4, "0 K", "start"));
      out.push(tx("lab a", W - 6, 40, it("w") + " = " + t.num(v.w, 0) + " J", "end"));
      out.push(tx("lab", W - 6, 58, (vi ? "bước " : "step ") + t.num(m.step, 0) + " K", "end"));
      return out.join("");
    },
  };
})());
