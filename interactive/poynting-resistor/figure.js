/* E1, chapter 13, fig:emw-poynting-wire. A resistor of 6 ohms, a wire of length L = 10 cm and radius a, with the
   voltage V across it and the current I = V/(6 ohms). As in der:emw-poynting-wire, E = V/L along the wire,
   B = mu0 I/(2 pi a) circles it at the surface, S = VI/(2 pi a L) points to the axis, and P = S 2 pi a L = VI.
   Left, the side view of figs/E1/e1-13-poynting-wire.py; right, the end view. The arrow of I grows as the cube root
   of I, the arrow of E as the square root of E, and the drawn radius of the wire as the square root of a. When V
   turns round, I, E and B turn round, and S still points to the axis. At the start values, 6 V and 1.0 mm, it is the
   still picture. */
phbFigure("poynting-resistor", (function () {
  var MU0 = 1.25663706127e-6, RES = 6, LEN = 0.10;
  var W = 410, H = 166, U = 34;
  function X(x) { return 8 + U * (x + 3.3); }
  function Y(y) { return 16 + U * (1.8 - y); }
  function EX(x) { return 272 + U * (x + 1.9); }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function head(c, x1, y1, x2, y2, h, w) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var bx = x2 - ux * h, by = y2 - uy * h;
    return '<polygon class="' + c + '" points="' + f(x2) + "," + f(y2) + " " + f(bx - uy * w) + "," + f(by + ux * w) +
      " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function arrow(c, hc, x1, y1, x2, y2, h, w) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    var bx = x2 - (x2 - x1) / n * h * 0.8, by = y2 - (y2 - y1) / n * h * 0.8;
    return ln(c, x1, y1, bx, by) + head(hc, x1, y1, x2, y2, h, w);
  }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  // B out of the page (a dot) or into it (a cross), in the accent or in ink
  function mark(out, x, y, r, sign, accent) {
    out.push(circ(accent ? "soft" : "axis", x, y, r, ' fill-opacity="0"'));
    if (sign > 0) out.push(circ(accent ? "dot-a" : "dot", x, y, 1.4));
    else {
      var d = r / Math.SQRT2, c = accent ? "soft" : "axis";
      out.push(ln(c, x - d, y - d, x + d, y + d), ln(c, x - d, y + d, x + d, y - d));
    }
  }
  function bold(s) { return '<tspan font-weight="700">' + s + "</tspan>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var I = v.V / RES, a = v.a * 1e-3, say = v.V > 0 ? "right" : (v.V < 0 ? "left" : "none");
      return { V: v.V, I: I, E: Math.abs(v.V) / LEN, B: MU0 * Math.abs(I) / (2 * Math.PI * a) * 1e3,
        S: Math.abs(v.V * I) / (2 * Math.PI * a * LEN) / 1e3, P: v.V * I, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      var sg = v.V > 0 ? 1 : (v.V < 0 ? -1 : 0), WD = 0.36 * Math.sqrt(v.a), RW = 0.4 * Math.sqrt(v.a);
      out.push(tx("lab", X(0), H - 8, vi ? "(a) nhìn từ bên" : "(a) side view"));
      out.push(tx("lab", EX(0), H - 8, vi ? "(b) nhìn từ đầu" : "(b) end view"));
      // (a) the side view
      out.push(ln("line", X(-3.2), Y(0), X(-1.8), Y(0)), ln("line", X(1.8), Y(0), X(3.2), Y(0)));
      out.push('<rect class="ground" x="' + f(X(-1.8)) + '" y="' + f(Y(WD)) + '" width="' + f(3.6 * U) + '" height="' +
        f(2 * WD * U) + '" rx="3"/>');
      if (sg) {
        var li = 0.9 * Math.cbrt(Math.abs(m.I)), le = 1.6 * Math.sqrt(Math.abs(v.V) / 6), x1, x2;
        x1 = sg > 0 ? -3.1 : -3.1 + li; x2 = sg > 0 ? -3.1 + li : -3.1;
        out.push(arrow("vel", "vel head", X(x1), Y(0.14), X(x2), Y(0.14), 6, 3));
        out.push(tx("lab", X(-3.1 + li / 2), Y(0.14) - 6, '<tspan class="it">I</tspan>'));
        x1 = -0.2 * sg - sg * le / 2; x2 = -0.2 * sg + sg * le / 2;   // the label at the tip stays inside the resistor
        out.push(arrow("vel", "vel head", X(x1), Y(0), X(x2), Y(0), 6, 3));
        out.push(tx("lab", X(x2) + sg * 5, Y(0) + 4, bold("E"), sg > 0 ? "start" : "end"));
        [-1.2, 0, 1.2].forEach(function (x) {
          mark(out, X(x), Y(1.3), 0.13 * U, sg, true);
          mark(out, X(x), Y(-1.3), 0.13 * U, -sg, true);
          out.push(arrow("vel", "vel head", X(x), Y(1.1), X(x), Y(WD + 0.05), 7, 3.4));
          out.push(arrow("vel", "vel head", X(x), Y(-1.1), X(x), Y(-WD - 0.05), 7, 3.4));
        });
        out.push(tx("lab a", X(1.5), Y(1.3) + 4, bold("B"), "start"));
        out.push(tx("lab", X(-1.2) - 6, Y(0.75) + 4, bold("S"), "end"));
      }
      // (b) the end view: the current out of the page when V > 0
      var cx = EX(0), cy = Y(0), rb = 1.05 * U, k, q;
      out.push(circ("ground", cx, cy, RW * U));
      if (sg) {
        mark(out, cx, cy, Math.min(0.14, RW * 0.6) * U, sg, false);
        q = 10 * Math.PI / 180;
        out.push('<path class="soft" fill-opacity="0" d="M' + f(cx + rb * Math.cos(q)) + "," + f(cy - rb * Math.sin(q)) +
          " A" + f(rb) + "," + f(rb) + " 0 1 0 " + f(cx + rb * Math.cos(q)) + "," + f(cy + rb * Math.sin(q)) + '"/>');
        if (sg > 0) {
          q = -q;   // anticlockwise: the head at 350 degrees
          out.push(head("fill-a", cx + rb * Math.cos(q) + 6 * Math.sin(q), cy - rb * Math.sin(q) + 6 * Math.cos(q),
            cx + rb * Math.cos(q) - 1 * Math.sin(q), cy - rb * Math.sin(q) - 1 * Math.cos(q), 7, 3));
        } else {
          out.push(head("fill-a", cx + rb * Math.cos(q) - 6 * Math.sin(q), cy - rb * Math.sin(q) - 6 * Math.cos(q),
            cx + rb * Math.cos(q) + 1 * Math.sin(q), cy - rb * Math.sin(q) + 1 * Math.cos(q), 7, 3));
        }
        q = 60 * Math.PI / 180;
        out.push(tx("lab a", cx + rb * Math.cos(q) + 4, cy - rb * Math.sin(q) - 4, bold("B"), "start"));
        for (k = 0; k < 8; k++) {
          q = (22.5 + 45 * k) * Math.PI / 180;
          out.push(arrow("vel", "vel head", cx + 1.6 * U * Math.cos(q), cy - 1.6 * U * Math.sin(q),
            cx + (RW + 0.1) * U * Math.cos(q), cy - (RW + 0.1) * U * Math.sin(q), 7, 3.4));
        }
        q = 202.5 * Math.PI / 180;
        out.push(tx("lab", cx + 1.6 * U * Math.cos(q) - 4, cy - 1.6 * U * Math.sin(q) + 4, bold("S"), "end"));
      }
      return out.join("");
    },
  };
})());
