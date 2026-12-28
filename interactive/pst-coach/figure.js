/* R1, chapter 2, fig:pst-coach. The flash in a coach L = 24 m long that moves at beta c, in the frame of the
   platform, as panel (b) of figs/R1/r1-02-coach.py. Three rows show the coach at t = 0, at t_r when the light meets
   the rear door, and at t_f when it catches the front door; at beta = 0 the rows are 0, 20.0 and 40.0 ns, as panel
   (a). The scale is 2.6 px for 1 m in every row, so the motion of the coach is to scale. A pulse that has arrived
   at a door is drawn larger in its row and is gone in the later rows. The start value beta = 0.6 is the still
   picture. */
phbFigure("pst-coach", (function () {
  var W = 470, H = 250, C = 0.299792458, L = 24, S = 2.6, X0 = 130, HC = 26;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  // an arrow from (x1, y1) to (x2, y2) with a head of 7 px, in the class c
  function arrow(c, x1, y1, x2, y2) {
    var d = Math.hypot(x2 - x1, y2 - y1);
    if (d < 1) { return ""; }
    var ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(bx) + '" y2="' + f(by) + '"/>' +
      '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " + f(bx - 3.5 * uy) + "," +
      f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.beta, tr = (L / 2) / ((1 + b) * C), tf = (L / 2) / ((1 - b) * C);
      return { beta: b, tr: tr, tf: tf, diff: tf - tr, say: b === 0 ? "rest" : "moving" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", b = v.beta, vel = b * C;   // vel in m/ns
      var n = t.num;                                   // the decimal mark and the minus sign of the page
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var times = b === 0 ? [0, m.tr / 2, m.tr] : [0, m.tr, m.tf];
      times.forEach(function (tt, k) {
        var y = 40 + 70 * k, shift = vel * tt, xr = X0 + S * (shift - L / 2), xf = X0 + S * (shift + L / 2);
        out.push(ln("ground", 10, y + HC, W - 10, y + HC));
        out.push(rect("soft", xr, y, xf - xr, HC), ln("line", xr, y, xr, y + HC), ln("line", xf, y, xf, y + HC));
        out.push(ln("ref", X0, y - 6, X0, y + HC + 6));
        out.push(tx("num", 10, y + HC / 2 + 4, it("t") + " = " + (tt === 0 ? "0" : n(tt, 1) + " ns"), "start"));
        if (k === 0) {
          out.push(tx("lab", xr, y - 6, vi ? "sau" : "rear"), tx("lab", xf, y - 6, vi ? "trước" : "front"));
          out.push(circ("dot-a", X0 + S * shift, y + HC / 2, 4));
        }
        // the two pulses, at -ct and +ct from the flash, while they have not arrived
        var eps = 1e-9;
        [[-1, m.tr], [1, m.tf]].forEach(function (p) {
          if (k === 0 || tt > p[1] + eps) { return; }
          var r = Math.abs(tt - p[1]) < eps ? 4.5 : 3;
          out.push(circ("dot-a", X0 + S * p[0] * C * tt, y + HC / 2, r));
        });
      });
      if (b > 0) {
        out.push(arrow("vel", X0 + S * 14, 20, X0 + S * 14 + 30 + 40 * b, 20));
        out.push(tx("lab vel", X0 + S * 14 + 36 + 40 * b, 24, n(b, 2) + it("c"), "start"));
      }
      out.push(tx("num", W - 10, H - 8, vi ? "hệ quy chiếu của sân ga" : "frame of the platform", "end"));
      return out.join("");
    },
  };
})());
