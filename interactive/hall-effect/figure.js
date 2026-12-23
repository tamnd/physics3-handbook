/* E1, chapter 7, fig:mag-hall. A strip of length 3.0 and width 1.2 (units of the drawing) with the current I toward
   the right in the field B, positive out of the page (dots) and negative into it (crosses), as in
   figs/E1/e1-07-hall.py. (a) Positive carriers drift to the right; (b) negative carriers drift to the left for the
   same current. The force q v_d x B points down for B out of the page in both cases and up for B into it; the edge
   that the carriers reach takes their sign, and the Hall field E_H points from the positive edge to the negative
   one. The drift arrow grows with I and the force arrow with I B: 0.45 and 0.3 units at 10 A and 1.0 T, the still
   picture. The readout is eq:mag-hall-voltage, V_H = IB/(nqt), and v_d = I/(nqwt), with e = 1.602176634e-19 C
   (_e1_07.py): the copper strip of ex:mag-hall-copper (n = 8.5e28 m^-3, w = 1.0 cm, t = 0.10 mm) and the sensor of
   ex:mag-hall-sensor (n = 1.0e22 m^-3, t = 10 µm, 1.0 mA). */
phbFigure("hall-effect", (function () {
  var E = 1.602176634e-19, NCU = 8.5e28, WCU = 1.0e-2, TCU = 1.0e-4, NS = 1.0e22, TS = 10e-6, IS = 1.0e-3;
  var L = 3.0, WS = 1.2, S = 44, W = 400, H = 138, Y0 = 84;
  function X(k, x) { return 40 + 200 * k + S * x; }
  function Y(y) { return Y0 - S * y; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = Math.min(6, 0.6 * n), w = h * 0.53, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function bold(s) { return '<tspan class="it" font-weight="700">' + s + "</tspan>"; }
  function bsub(s, i) { return bold(s) + '<tspan class="sub" dy="3">' + i + '</tspan><tspan dy="-3">\u200b</tspan>'; }

  function strip(k, sign, v) {
    var out = [], x, y, IB = v.I * v.B, on = Math.abs(IB) > 1e-12, down = v.B > 0, p = [1.5, 0.6];
    out.push('<rect class="body" x="' + f(X(k, 0)) + '" y="' + f(Y(WS)) + '" width="' + f(S * L) + '" height="' +
      f(S * WS) + '"/>');
    // the field: dots out of the page, crosses into it, on the grid of the still program
    if (Math.abs(v.B) > 1e-12) {
      for (x = 0.25; x <= L - 0.25 + 1e-9; x += 0.45) {
        for (y = 0.25; y <= WS - 0.2 + 1e-9; y += 0.45) {
          if (Math.abs(x - 1.5) < 0.4 || x > 2.2 || (Math.abs(y - 0.6) < 0.2 && Math.abs(x - 1.5) < 0.8)) continue;
          if (v.B > 0) out.push(circ("dot-a", X(k, x), Y(y), 1.7));
          else out.push(ln("force", X(k, x) - 2.6, Y(y) - 2.6, X(k, x) + 2.6, Y(y) + 2.6),
            ln("force", X(k, x) - 2.6, Y(y) + 2.6, X(k, x) + 2.6, Y(y) - 2.6));
        }
      }
      out.push(tx("lab a", X(k, L) + 4, Y(WS) - 4, bold("B"), "start"));
    }
    // the leads and the current
    out.push(ln("line", X(k, L), Y(WS / 2), X(k, L + 0.4), Y(WS / 2)));
    out.push(arrow("vel", X(k, -0.6), Y(WS / 2), X(k, 0), Y(WS / 2)), tx("lab", X(k, -0.3), Y(WS / 2) - 6, it("I")));
    // the charges on the edges: the edge that the force points to takes the sign of the carriers
    var len = 0.3 * Math.abs(IB) / 10;
    if (on) {
      var pushed = sign > 0 ? "+" : "−", other = sign > 0 ? "−" : "+";
      var low = down ? pushed : other, up = down ? other : pushed;
      for (x = 0.3; x < L; x += 0.4) {
        var mid = Math.abs(x - 1.5) < 1e-6 && len > 0.3;     // keep the sign under the tip of a long force arrow away
        if (!(mid && down)) out.push(tx(low === "+" ? "num a" : "num", X(k, x), Y(0.1) + 3.5, low));
        if (!(mid && !down)) out.push(tx(up === "+" ? "num a" : "num", X(k, x), Y(WS - 0.1) + 3.5, up));
      }
      // the Hall field, from the positive edge to the negative edge
      var plusLow = low === "+";
      out.push(arrow("vel", X(k, 2.4), Y(plusLow ? 0.3 : 0.9), X(k, 2.4), Y(plusLow ? 0.9 : 0.3)));
      out.push(tx("lab", X(k, 2.4) + 5, Y(0.6) + 4, bsub("E", "H"), "start"));
    }
    // one carrier, its drift and the magnetic force on it
    out.push(circ(sign > 0 ? "soft" : "body", X(k, p[0]), Y(p[1]), 5));
    out.push(tx(sign > 0 ? "num a" : "num", X(k, p[0]), Y(p[1]) + 3.5, sign > 0 ? "+" : "−"));
    if (v.I > 0) {
      var d = 0.45 * v.I / 10;
      if (S * d > 2) out.push(arrow("vel", X(k, p[0] + 0.15 * sign), Y(p[1]), X(k, p[0] + (0.15 + d) * sign), Y(p[1])));
      out.push(tx("lab", X(k, p[0] + Math.max(0.15 + d / 2, 0.36) * sign), Y(p[1]) - 6, bsub("v", "d")));
    }
    if (on) {
      var s = down ? -1 : 1;
      if (S * len > 2) out.push(arrow("force", X(k, p[0]), Y(p[1] + 0.13 * s), X(k, p[0]), Y(p[1] + (0.13 + len) * s)));
      // the name of the force beyond the edge that it points to, clear of the drift and the field
      out.push(tx("lab", X(k, p[0]), down ? Y(0) + 13 : Y(WS) - 5, it("q") + bsub("v", "d") + " × " + bold("B")));
    }
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var on = Math.abs(v.I * v.B) > 1e-12;
      return { I: v.I, B: v.B, vd: v.I / (NCU * E * WCU * TCU) * 1e3, VH: Math.abs(v.I * v.B) / (NCU * E * TCU) * 1e6,
        Vs: Math.abs(IS * v.B) / (NS * E * TS) * 1e3, say: !on ? "zero" : (v.B > 0 ? "up" : "down") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      out.push(strip(0, 1, v), strip(1, -1, v));
      out.push(tx("num", X(0, 1.5), Y0 + 30, vi ? "(a) hạt tải điện dương" : "(a) positive carriers"),
        tx("num", X(1, 1.5), Y0 + 30, vi ? "(b) hạt tải điện âm" : "(b) negative carriers"));
      out.push(tx("num", W / 2, H - 6, it("I") + " = " + t.num(v.I, 1) + " A, " + it("B") + " = " + t.num(v.B, 1).replace("-", "−") + " T"));
      return out.join("");
    },
  };
})());
