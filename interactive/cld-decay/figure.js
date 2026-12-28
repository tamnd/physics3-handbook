/* R1, chapter 9, fig:cld-decay. A neutral pion decays into two photons, as figs/R1/r1-09-decay.py, drawn as momenta
   times c in MeV on one scale. Above, the rest frame of the pion: the photons fly apart with p* c = 67.49 MeV at the
   angle theta* and theta* + 180 degrees, and every direction ends on the circle. Below, the laboratory, in which the
   pion moves at beta c along x: by eq:cld-flight photon 1 has E1 = gamma p* c (1 + beta cos theta*) and photon 2
   E2 = gamma p* c (1 - beta cos theta*), and the momenta end on the ellipse of eq:cld-ellipse, with the centre at
   gamma beta p* c, the semi-axes gamma p* c and p* c, and the origin at a focus. The start value is the figure,
   beta = 0.8 and theta* = 45 degrees: E1 = 176.11 MeV and E2 = 48.85 MeV. A bar of 100 MeV gives the scale of both
   panels in place of numbers on the axis, which the ellipse would cross. */
phbFigure("cld-decay", (function () {
  var W = 460, H = 290, PS = 134.9768 / 2, S = 0.7;          // p* c in MeV, px per MeV
  var RX = 90, RY = 72, LX = 78, LY = 220;                   // the origins of the two panels in px
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function arrow(c, h, x1, y1, x2, y2) {
    var d = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + h + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 3.5 * uy) + "," + f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }
  function poly(c, pts) {
    return '<polygon class="' + c + '" fill="none" points="' + pts.map(function (q) { return f(q[0]) + "," + f(q[1]); })
      .join(" ") + '"/>';
  }
  // the name of a photon beyond the tip of its arrow, farther along x than along y; near the x axis it moves up for photon 1, down for photon 2
  function name(c, ox, oy, x, y, k, up) {
    var d = Math.hypot(x - ox, y - oy) || 1, ux = (x - ox) / d, uy = (y - oy) / d;
    var g = 4 + 11 * Math.abs(ux) + 8 * Math.abs(uy), cx = x + g * ux, cy = y + g * uy;
    if (Math.abs(uy) < 0.45) { cy += up ? -9 : 9; }
    return tx(c, cx, cy + 4, it("γ") + sub(k));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.beta, g = 1 / Math.sqrt(1 - b * b), th = v.theta * Math.PI / 180, c = Math.cos(th), s = Math.sin(th);
      if (Math.abs(s) < 1e-12) { s = 0; }
      var E1 = g * PS * (1 + b * c), E2 = g * PS * (1 - b * c);
      var x1 = g * PS * (c + b), y1 = PS * s, x2 = g * PS * (b - c), y2 = -PS * s;
      var cosOpen = Math.max(-1, Math.min(1, (x1 * x2 + y1 * y2) / (E1 * E2)));
      var say = b === 0 ? "rest" : (b >= 0.9 - 1e-9 ? "fast" : "move");
      return { gamma: g, E1: E1, E2: E2, Etot: E1 + E2, x1: x1, y1: y1, x2: x2, y2: y2,
        open: Math.acos(cosOpen) * 180 / Math.PI, say: say };
    },
    draw: function (v, m, t) {
      var out = [], k, vi = t.lang === "vi", n = function (x, d) { return t.num(x, d); };
      var th = v.theta * Math.PI / 180, c = Math.cos(th), s = Math.sin(th);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // (a) the rest frame: the axes, the circle and the two photons
      out.push(ln("axis", RX - 52, RY, RX + 52, RY));
      var circ = [];
      for (k = 0; k < 96; k++) { circ.push([RX + S * PS * Math.cos(2 * Math.PI * k / 96), RY - S * PS * Math.sin(2 * Math.PI * k / 96)]); }
      out.push(poly("line", circ));
      var r1 = [RX + S * PS * c, RY - S * PS * s], r2 = [RX - S * PS * c, RY + S * PS * s];
      out.push(arrow("path", "fill-a", RX, RY, r1[0], r1[1]), arrow("line", "fill-ink", RX, RY, r2[0], r2[1]));
      out.push(name("lab a", RX, RY, r1[0], r1[1], "1", true), name("lab", RX, RY, r2[0], r2[1], "2", false));
      out.push(tx("lab", 8, 16, "(a)", "start"));
      // (b) the laboratory: the x axis with ticks every 100 MeV, and a bar of 100 MeV for the scale of both panels
      out.push(arrow("axis", "fill-ink", LX - 66, LY, 410, LY));
      for (k = 1; k <= 4; k++) { out.push(ln("tick", LX + S * 100 * k, LY, LX + S * 100 * k, LY + 4)); }
      out.push(tx("lab", 414, LY + 4, it("p") + sub("x") + it("c"), "start"));
      var B = 385, BY = 168;
      out.push(ln("line", B, BY, B + S * 100, BY), ln("line", B, BY - 4, B, BY + 4), ln("line", B + S * 100, BY - 4, B + S * 100, BY + 4));
      out.push(tx("lab", B + S * 50, BY - 9, "100 MeV"));
      var ell = [], cx = m.gamma * v.beta * PS;
      for (k = 0; k < 120; k++) {
        ell.push([LX + S * (cx + m.gamma * PS * Math.cos(2 * Math.PI * k / 120)), LY - S * PS * Math.sin(2 * Math.PI * k / 120)]);
      }
      out.push(poly("line", ell));
      var l1 = [LX + S * m.x1, LY - S * m.y1], l2 = [LX + S * m.x2, LY - S * m.y2];
      out.push(arrow("path", "fill-a", LX, LY, l1[0], l1[1]), arrow("line", "fill-ink", LX, LY, l2[0], l2[1]));
      out.push(name("lab a", LX, LY, l1[0], l1[1], "1", true), name("lab", LX, LY, l2[0], l2[1], "2", false));
      out.push('<circle class="dot" cx="' + f(LX) + '" cy="' + f(LY) + '" r="2.2"/>');
      out.push(tx("lab", 8, LY - 60, "(b)", "start"));
      // the numbers at the top right
      var xr = 196, y = 22;
      var rows = [
        ["lab", (v.beta < 0.005 ? (vi ? "pion đứng yên" : "pion at rest") : (vi ? "pion có tốc độ " : "pion at ") + n(v.beta, 2) + it("c")) + ",  " + it("θ") + sup("*") + " = " + n(v.theta, 0) + "°"],
        ["lab a", it("E") + sub("1") + " = " + n(m.E1, 2) + " MeV"],
        ["lab", it("E") + sub("2") + " = " + n(m.E2, 2) + " MeV"],
        ["lab", it("E") + sub("1") + " + " + it("E") + sub("2") + " = " + it("γmc") + sup("2") + " = " + n(m.Etot, 2) + " MeV"],
        ["lab", (vi ? "góc giữa hai photon: " : "angle between the photons: ") + n(m.open, 1) + "°"],
      ];
      rows.forEach(function (r) { out.push(tx(r[0], xr, y, r[1], "start")); y += 18; });
      return out.join("");
    },
  };
})());
