/* R1, chapter 8, fig:emc-triangle. The energy, the momentum and the mass of an electron of kinetic energy K, in MeV,
   as figs/R1/r1-08-triangle.py. Above, the right triangle of eq:emc-relation: the upright leg mc^2 = 0.511 MeV, the
   leg pc across, the long side E = mc^2 + K, and the angle theta at the top, with sin theta = pc/E = beta
   (eq:emc-velocity). Below, E against pc on one scale: the electron, solid; E = pc of a particle of zero mass,
   dashed; Newton's E = mc^2 + (pc)^2/(2 mc^2), dotted. The dot marks the electron of the triangle. The start value
   is the electron of K = 1 MeV of the figure. */
phbFigure("emc-triangle", (function () {
  var W = 460, H = 272, MC2 = 0.51099895;
  var TX = 34, TY = 98, T = 112;                             // the right angle of the triangle in px, px per MeV
  var GX = 46, GY = 250, G = 32, GM = 3.6;                   // the origin of the graph in px, px per MeV, its end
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
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function arrow(c, h, x1, y1, x2, y2) {
    var d = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + h + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 3.5 * uy) + "," + f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }
  function gx(p) { return GX + G * p; }
  function gy(e) { return GY - G * e; }
  function poly(c, pts, extra) {
    return '<polyline class="' + c + '" fill="none" points="' + pts.map(function (q) { return f(q[0]) + "," + f(q[1]); })
      .join(" ") + '"' + (extra || "") + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var K = v.K, E = MC2 + K, pc = Math.sqrt(E * E - MC2 * MC2), b = pc / E;
      var say = K === 0 ? "rest" : (K < 0.1 - 1e-9 ? "slow" : (K >= 2 - 1e-9 ? "fast" : "move"));
      return { E: E, pc: pc, beta: b, gamma: E / MC2, theta: Math.asin(b) * 180 / Math.PI, newton: MC2 + pc * pc / (2 * MC2),
        say: say };
    },
    draw: function (v, m, t) {
      var out = [], k, vi = t.lang === "vi";
      var n = function (x, d) { return t.num(x, d); };    // every number here is positive
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the triangle: the right angle at (TX, TY), mc^2 up, pc across, E from the top to the far corner
      var w = T * m.pc, h = T * MC2, top = TY - h, far = TX + w;
      out.push(ln("path", TX, TY, TX, top), ln("path", TX, TY, far, TY), ln("path", TX, top, far, TY));
      if (w > 14) {
        out.push('<polyline class="muted" fill="none" points="' + f(TX) + "," + f(TY - 7) + " " + f(TX + 7) + "," +
          f(TY - 7) + " " + f(TX + 7) + "," + f(TY) + '"/>');
      }
      out.push(tx("lab", TX - 6, TY - h / 2 + 4, it("mc") + sup("2"), "end"));
      if (w > 30) { out.push(tx("lab", TX + w / 2, TY + 15, it("pc"))); }
      var len = Math.hypot(w, h), nx = h / len, ny = -w / len;            // the normal of the long side, up and right
      out.push(tx("lab", TX + w / 2 + 10 * nx + 3, TY - h / 2 + 10 * ny + 4, it("E"), "start"));
      if (m.theta >= 25) {                                               // the angle at the top, from down to E
        var th = m.theta * Math.PI / 180, r = 18, d = Math.max(r + 11, 9 / Math.sin(th / 2));
        out.push('<path class="muted" d="M' + f(TX) + "," + f(top + r) + " A" + r + "," + r + " 0 0 0 " +
          f(TX + r * Math.sin(th)) + "," + f(top + r * Math.cos(th)) + '"/>');
        out.push(tx("lab", TX + d * Math.sin(th / 2), top + d * Math.cos(th / 2) + 4, it("θ")));
      }
      // the graph of E against pc, on one scale
      var xe = gx(GM) + 10, ye = gy(GM) - 8;
      out.push(arrow("axis", "fill-ink", GX - 6, GY, xe, GY), arrow("axis", "fill-ink", GX, GY + 6, GX, ye));
      for (k = 1; k <= 3; k++) {
        out.push(ln("tick", gx(k), GY, gx(k), GY + 4), tx("num", gx(k), GY + 14, n(k, 0)));
        out.push(ln("tick", GX - 4, gy(k), GX, gy(k)), tx("num", GX - 7, gy(k) + 3.5, n(k, 0), "end"));
      }
      out.push(tx("lab", xe + 4, GY + 4, it("pc") + " (MeV)", "start"), tx("lab", GX + 6, ye + 7, it("E") + " (MeV)", "start"));
      out.push(ln("ref", gx(0), gy(0), gx(GM), gy(GM)));
      var el = [], nw = [], p;
      for (k = 0; k <= 60; k++) {
        p = 3.55 * k / 60; el.push([gx(p), gy(Math.sqrt(p * p + MC2 * MC2))]);
        p = Math.sqrt((GM - MC2) * 2 * MC2) * k / 60; nw.push([gx(p), gy(MC2 + p * p / (2 * MC2))]);
      }
      out.push(poly("muted", nw, ' stroke-dasharray="1.5 2" style="stroke-width:1.2"'), poly("path", el));
      out.push('<circle class="dot-a" cx="' + f(gx(m.pc)) + '" cy="' + f(gy(m.E)) + '" r="3.2"/>');
      // the numbers, and the key of the three curves, at the right of the graph
      var xr = 236, y = 112;
      var rows = [
        ["lab a", it("K") + " = " + n(v.K, 2) + " MeV"],
        ["lab", it("E") + " = " + n(m.E, 3) + " MeV,  " + it("pc") + " = " + n(m.pc, 3) + " MeV"],
        ["lab", "sin " + it("θ") + " = " + it("β") + " = " + n(m.beta, 3) + ",  " + it("θ") + " = " + n(m.theta, 1) + "°"],
        ["lab", (vi ? "Newton cho " : "Newton gives ") + it("E") + " = " + n(m.newton, 3) + " MeV"],
        null,
      ];
      rows.forEach(function (r) {
        y += r ? 17 : 6;
        if (r) { out.push(tx(r[0], xr, y, r[1], "start")); }
      });
      var keys = [["path", "", "electron"], ["ref", "", (vi ? "khối lượng bằng không, " : "zero mass, ") + it("E") + " = " + it("pc")],
        ["muted", ' stroke-dasharray="1.5 2" style="stroke-width:1.2"', "Newton"]];
      keys.forEach(function (q) {
        y += 16;
        out.push(ln(q[0], xr, y - 4, xr + 22, y - 4, q[1]), tx("num", xr + 28, y, q[2], "start"));
      });
      return out.join("");
    },
  };
})());
