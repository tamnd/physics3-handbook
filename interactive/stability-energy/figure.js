/* M1, chapter 10, fig:stability-energy. (a) The box of figs/M1/m1-10-stability-energy.py, b = 0.40 m wide and
   h = 0.80 m high, turned by phi about its lower right edge E, with the mark of its centre of gravity G, the dashed
   vertical through G and the angle phi between the vertical at E and the right side of the box. (b) y(phi) from 0 to
   90 degrees, the top of the hill at phi_tip, and the reader's point. */
phbFigure("stability-energy", (function () {
  var BW = 0.40, BH = 0.80, TIP = Math.atan(BW / BH) * 180 / Math.PI;
  var W = 360, H = 168, S = 120, EX = 74, GY = 140;                    // (a): S px for one metre, the edge E at (EX, GY)
  var L = 206, R = 340, T = 24, B = 140;                               // (b): phi from 0 to 90, y from 0 to 0.5 m
  function X(p) { return L + (R - L) * p / 90; }
  function Y(y) { return B - (B - T) * y / 0.5; }
  function ycg(p) { var a = p * (Math.PI / 180); return BH / 2 * Math.cos(a) + BW / 2 * Math.sin(a); }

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
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200a</tspan>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.phi * (Math.PI / 180), xg = BW / 2 * Math.cos(a) - BH / 2 * Math.sin(a);
      return { phi: v.phi, y: ycg(v.phi), xg: xg, d: Math.abs(xg), tip: TIP, ymax: Math.sqrt(BW * BW + BH * BH) / 2,
        say: v.phi === 0 ? "upright" : v.phi === 90 ? "side" : Math.abs(xg) < 0.002 ? "edge" : xg > 0 ? "back" : "over" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var a = v.phi * (Math.PI / 180), c = Math.cos(a), s = Math.sin(a);
      // a point of the box, (u, w) in metres from E before the turn, on the page after the turn (clockwise by phi)
      function P(u, w) { return [EX + S * (u * c + w * s), GY - S * (-u * s + w * c)]; }
      out.push(ln("axis", 12, GY, 180, GY));
      for (var x = 16; x < 178; x += 8) out.push(ln("muted", x, GY + 5, x + 4, GY));
      var box = [P(-BW, 0), P(0, 0), P(0, BH), P(-BW, BH)];
      out.push('<polygon class="ground" stroke-width="1.5" points="' + box.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>');
      // phi: from the vertical at E to the right side of the box
      if (v.phi >= 3) {
        var ra = 26;
        out.push(ln("ref", EX, GY, EX, GY - ra - 8));
        out.push('<path class="line" stroke-width="1" d="M' + f(EX) + " " + f(GY - ra) + " A" + ra + " " + ra + " 0 0 1 " +
          f(EX + ra * s) + " " + f(GY - ra * c) + '"/>');
        var am = v.phi < 55 ? a + 0.3 : a / 2, rl = v.phi < 55 ? ra + 2 : ra - 9;
        out.push(tx("lab", EX + rl * Math.sin(am), GY - rl * Math.cos(am) + 4, it("φ")));
      }
      // G and the vertical through it
      var g = P(-BW / 2, BH / 2);
      out.push(ln("alt", g[0], g[1] - 14, g[0], GY));
      out.push('<circle class="body" cx="' + f(g[0]) + '" cy="' + f(g[1]) + '" r="5" stroke-width="1.2"/>');
      [0, Math.PI].forEach(function (b0) {
        out.push('<path class="fill-ink" d="M' + f(g[0]) + " " + f(g[1]) + " L" + f(g[0] + 5 * Math.cos(b0)) + " " +
          f(g[1] - 5 * Math.sin(b0)) + " A5 5 0 0 0 " + f(g[0] + 5 * Math.cos(b0 + Math.PI / 2)) + " " +
          f(g[1] - 5 * Math.sin(b0 + Math.PI / 2)) + ' Z"/>');
      });
      out.push('<circle class="dot-a" cx="' + EX + '" cy="' + GY + '" r="2.6"/>');
      out.push(tx("lab", EX + 2, GY + 15, it("E"), "start"));
      // (b) the graph
      out.push(ln("axis", L, B, R + 2, B), ln("axis", L, B, L, T - 6));
      [0, 30, 60, 90].forEach(function (p) {
        out.push(ln("tick", X(p), B, X(p), B + 3), tx("num", X(p), B + 13, p ? p + "°" : "0"));
      });
      [0, 0.1, 0.2, 0.3, 0.4, 0.5].forEach(function (y) {
        out.push(ln("tick", L - 3, Y(y), L, Y(y)));
        if (y === 0 || y === 0.2 || y === 0.4) out.push(tx("num", L - 5, Y(y) + 3.5, t.num(y, y ? 1 : 0), "end"));
      });
      out.push(tx("lab", (L + R) / 2, B + 27, it("φ")), tx("lab", L - 4, T - 10, it("y") + " (m)", "end"));
      var pts = [];
      for (var k = 0; k <= 90; k++) pts.push(f(X(k)) + " " + f(Y(ycg(k))));
      out.push('<path class="line" d="M' + pts.join(" L") + '"/>');
      out.push(ln("ref", X(TIP), Y(0), X(TIP), Y(m.ymax)), '<circle class="dot" cx="' + f(X(TIP)) + '" cy="' +
        f(Y(m.ymax)) + '" r="2.6"/>');
      out.push(tx("num", X(TIP), Y(m.ymax) - 7, t.num(m.ymax, 3)));
      out.push(tx("lab", X(TIP) + 4, B - 5, it("φ") + sub("tip"), "start"));
      if (vi) out.push(tx("num", (L + X(TIP)) / 2, Y(0.13), "trở lại"));
      else out.push(tx("num", (L + X(TIP)) / 2, Y(0.16), "falls"), tx("num", (L + X(TIP)) / 2, Y(0.16) + 11, "back"));
      out.push(tx("num", X(62), Y(0.13), vi ? "đổ" : "falls over"));
      out.push('<circle class="dot-a" cx="' + f(X(v.phi)) + '" cy="' + f(Y(m.y)) + '" r="3.6"/>');
      return out.join("");
    },
  };
})());
