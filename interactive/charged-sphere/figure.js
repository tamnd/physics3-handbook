/* E1, chapter 4, fig:pot-sphere-potential. The potential and the field of a charged shell and of a uniform ball, both
   with Q = 20 nC and R = 5.0 cm, as in the still picture, figs/E1/e1-04-sphere-potential.py. With r in cm, V in kV and
   E in kV/m, kQ = 17.975 kV cm (k = 1/(4 pi eps0) of figs/E1/_e1_04.py). Outside, both are a point charge: V = kQ/r,
   E = kQ/r^2. Inside the shell V = kQ/R and E = 0; inside the ball V = kQ(3R^2 - r^2)/(2R^3), 5.39 kV at the centre,
   and E = kQr/R^3. The reader moves a point r; the dots mark both curves there, and a short line on the potential of
   the ball has the slope -E. At r = R = 5 cm it is the still picture, with the dot of 71.9 kV/m at the surface. */
phbFigure("charged-sphere", (function () {
  var K = 1 / (4 * Math.PI * 8.8541878188e-12), KQ = K * 20e-9 * 100 / 1000, R = 5.0;
  var PX = [40, 268], GW = 170, GT = 22, GB = 158, W = 456, H = 196;
  var PANELS = [{ ymax: 6, ticks: [0, 2, 4, 6], name: "V", unit: "kV" },
    { ymax: 80, ticks: [0, 20, 40, 60, 80], name: "E", unit: "kV/m" }];

  function vShell(r) { return KQ / Math.max(r, R); }
  function vBall(r) { return r < R ? KQ * (3 * R * R - r * r) / (2 * R * R * R) : KQ / r; }
  function eShell(r) { return r < R ? 0 : KQ / (r * r) * 100; }
  function eBall(r) { return r < R ? KQ * r / (R * R * R) * 100 : KQ / (r * r) * 100; }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, more) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (more || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = v.r;
      return { r: r, Vb: vBall(r), Vs: vShell(r), Eb: eBall(r), Es: eShell(r),
        say: Math.abs(r - R) < 1e-9 ? "surface" : (r < R ? "inside" : "outside") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", r = v.r;
      PANELS.forEach(function (p, k) {
        var ox = PX[k];
        function GX(x) { return ox + GW * x / 20; }
        function GY(y) { return GB - (GB - GT) * y / p.ymax; }
        function curve(c, g, a, b, more) {
          var pts = [];
          for (var i = 0; i <= 200; i++) { var x = a + (b - a) * i / 200; pts.push(f(GX(x)) + "," + f(GY(g(x)))); }
          return '<polyline class="' + c + '" points="' + pts.join(" ") + '"' + (more || "") + "/>";
        }
        [5, 10, 15, 20].forEach(function (x) { out.push(ln("grid", GX(x), GT, GX(x), GB)); });
        p.ticks.slice(1).forEach(function (y) { out.push(ln("grid", GX(0), GY(y), GX(20), GY(y))); });
        out.push(ln("axis", GX(0), GB, GX(20), GB), ln("axis", GX(0), GB, GX(0), GT));
        [0, 5, 10, 15, 20].forEach(function (x) { out.push(ln("tick", GX(x), GB, GX(x), GB - 3), tx("num", GX(x), GB + 12, String(x))); });
        p.ticks.forEach(function (y) { out.push(ln("tick", GX(0), GY(y), GX(0) + 3, GY(y)), tx("num", GX(0) - 4, GY(y) + 3.5, String(y), "end")); });
        out.push(tx("num", GX(20), GB + 25, it("r") + " (cm)", "end"));
        out.push(tx("num", GX(0) - 4, GT - 9, it(p.name) + " (" + p.unit + ")", "start"));
        // the surface r = R, dotted, and its name
        var top = k === 0 ? 5.5 : 75, rl = k === 0 ? 1.0 : 74;
        out.push(ln("muted", GX(R), GY(0), GX(R), GY(top), ' stroke-dasharray="1 2.5"'));
        out.push(tx("lab", GX(R) - 4, GY(rl) + 4, it("R"), "end"));
        out.push(ln("ref", GX(r), GT, GX(r), GB));
        var shellName = vi ? "vỏ cầu" : "shell", ballName = vi ? "quả cầu đặc" : "ball";
        if (k === 0) {
          out.push(curve("line", vShell, 0, 20, ' stroke-dasharray="5 3"'), curve("path", vBall, 0, 20));
          // the line through the point with the slope -E of the ball, 1.2 cm to each side
          var s = -eBall(r) / 100, a0 = Math.max(0, r - 1.2), a1 = Math.min(20, r + 1.2);
          out.push(ln("tick", GX(a0), GY(vBall(r) + s * (a0 - r)), GX(a1), GY(vBall(r) + s * (a1 - r))));
          out.push('<circle class="dot-a" cx="' + f(GX(0)) + '" cy="' + f(GY(vBall(0))) + '" r="2.6"/>');
          out.push(tx("lab a", GX(0) + 6, GY(vBall(0)) - 6, t.num(vBall(0), 2) + " kV", "start"));
          out.push('<circle class="dot" cx="' + f(GX(r)) + '" cy="' + f(GY(vShell(r))) + '" r="2.6"/>');
          out.push('<circle class="dot-a" cx="' + f(GX(r)) + '" cy="' + f(GY(vBall(r))) + '" r="2.6"/>');
        } else {
          out.push(curve("line", eShell, 0, R - 1e-9, ' stroke-dasharray="5 3"'), curve("line", eShell, R, 20, ' stroke-dasharray="5 3"'));
          out.push(curve("path", eBall, 0, R), curve("path", eBall, R, 20));
          out.push('<circle class="dot" cx="' + f(GX(r)) + '" cy="' + f(GY(eShell(r))) + '" r="2.6"/>');
          out.push('<circle class="dot-a" cx="' + f(GX(r)) + '" cy="' + f(GY(eBall(r))) + '" r="2.6"/>');
          // the value: inside, up and to the right of the point, below the steep line; outside, beside the point
          var val = t.num(eBall(r), 1) + " kV/m";
          if (r < R) out.push(tx("lab a", GX(r) + 6, GY(eBall(r)) - 6, val, "start"));
          else if (r <= 14) out.push(tx("lab a", GX(r) + 6, GY(eBall(r)) + 4, val, "start"));
          else out.push(tx("lab a", GX(r) - 6, GY(eBall(r)) - 6, val, "end"));
        }
        // the names of the curves, once, in the top right corner of (a), which the curves never reach
        if (k === 0) out.push(ln("path", GX(11.5), GT + 5, GX(13.5), GT + 5), tx("lab a", GX(14), GT + 9, ballName, "start"));
        if (k === 0) out.push(ln("line", GX(11.5), GT + 19, GX(13.5), GT + 19, ' stroke-dasharray="5 3"'), tx("lab", GX(14), GT + 23, shellName, "start"));
        out.push(tx("num", GX(10), H - 3, k === 0 ? (vi ? "(a) điện thế" : "(a) the potential") : (vi ? "(b) điện trường" : "(b) the field")));
      });
      return out.join("");
    },
  };
})());
