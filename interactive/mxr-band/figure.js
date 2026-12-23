/* T1, chapter 11, fig:mxr-band-warming. The warming of a band of ideal rubber stretched fast from rest to
   lambda times its length (sec:mxr-rubber). The tension over the unstretched cross-section is
   f/A0 = mu (lambda - 1/lambda^2) (eq:mxr-band-law), the work for each cubic metre is
   W/V0 = mu (lambda^2/2 + 1/lambda - 3/2) (eq:mxr-band-work), and the warming is W/(V0 rho c), with mu = 0.40 MPa,
   rho = 920 kg/m3 and c = 1880 J/(kg K). The strip at the top shows the band at rest and stretched. At the start
   value, lambda = 4, the warming is 1.56 K, as in ex:mxr-band-twice and the still picture
   figs/T1/t1-11-band-warming.py. */
phbFigure("mxr-band", (function () {
  var W = 380, H = 255, X0 = 50, X1 = 340, Y0 = 225, Y1 = 90, TMAX = 3, G = 0.40, RC = 920 * 1880, U = 36;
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
  function px(l) { return X0 + (X1 - X0) * (l - 1) / 4; }
  function py(d) { return Y0 - (Y0 - Y1) * d / TMAX; }
  function work(l) { return G * (l * l / 2 + 1 / l - 1.5); }
  function warm(l) { return work(l) * 1e6 / RC; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var l = v.lam;
      return { tension: G * (l - 1 / (l * l)), work: work(l), dt: warm(l), say: "band" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, l, pts = [], wid = 10 / Math.sqrt(v.lam);
      // the band at rest and stretched, 36 px for each rest length
      out.push('<rect class="body" x="' + X0 + '" y="18" width="' + f(U) + '" height="10"/>');
      out.push('<rect class="fill-a" x="' + X0 + '" y="' + f(48 - wid / 2) + '" width="' + f(v.lam * U) +
        '" height="' + f(wid) + '"/>');
      out.push(tx("lab", X1, 27, vi ? "lúc nghỉ" : "at rest", "end"));
      out.push(tx("lab", X1, 66, (vi ? "kéo nhanh, ΔT = " : "stretched fast, ΔT = ") + t.num(m.dt, 2) + " K", "end"));
      for (k = 1; k <= 5; k++) {
        out.push('<line class="grid" x1="' + f(px(k)) + '" y1="' + Y0 + '" x2="' + f(px(k)) + '" y2="' + Y1 + '"/>');
        out.push('<line class="tick" x1="' + f(px(k)) + '" y1="' + Y0 + '" x2="' + f(px(k)) + '" y2="' + (Y0 + 4) + '"/>');
        out.push(tx("num", px(k), Y0 + 15, String(k)));
      }
      for (k = 0; k <= TMAX; k++) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + f(py(k)) + '" x2="' + X1 + '" y2="' + f(py(k)) + '"/>');
        out.push('<line class="tick" x1="' + (X0 - 4) + '" y1="' + f(py(k)) + '" x2="' + X0 + '" y2="' + f(py(k)) + '"/>');
        out.push(tx("num", X0 - 7, py(k) + 3, String(k), "end"));
      }
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 6) + '"/>');
      out.push(tx("lab", X1 + 8, Y0 + 28, it("λ"), "end"));
      out.push(tx("lab", X0 + 6, Y1 - 4, "Δ" + it("T") + " (K)", "start"));
      for (l = 1; l <= 5.0001; l += 0.05) pts.push(f(px(l)) + "," + f(py(warm(l))));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push('<line class="ref" x1="' + f(px(v.lam)) + '" y1="' + Y0 + '" x2="' + f(px(v.lam)) + '" y2="' +
        f(py(m.dt)) + '"/>');
      out.push('<circle class="dot-a" cx="' + f(px(v.lam)) + '" cy="' + f(py(m.dt)) + '" r="3.5"/>');
      return out.join("");
    },
  };
})());
