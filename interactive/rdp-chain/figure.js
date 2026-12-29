/* F7, chapter 1, fig:rdp-regulus-chain, moving: Ptolemy's chain from the Sun to Regulus on 23 February 139, with an
   error d added to the place of his Sun, in the model of the still program figs/F7/f7-01-regulus-chain.py. Ptolemy's
   numbers (Halma 1816, volume 2, page 12): the Sun at Pisces 3 1/20 degrees, 333.05 degrees; the Moon at Gemini 5 1/6,
   92 1/8 degrees east of the Sun at 5 1/2 hours after noon; half an hour later at Gemini 5 1/3, after 1/4 degree of
   motion east and 1/12 degree of parallax west; Regulus 57 1/6 degrees east of it, at Leo 2 1/2, 122.5 degrees. The
   measured arcs stay as they are, so the Moon and Regulus move by d with the Sun. The true longitude of Regulus that
   evening is the line of the still program f7-01-regulus-time.py in AD 139: 120.37 degrees at the year -127.5 and
   124.038 degrees at AD 137.5. The line of longitude runs from 322 to 492 degrees, unwrapped past 360, as in the
   still. The true Regulus is the accent dot under the line. At the start value d = 0 the marks are those of the
   still. */
phbFigure("rdp-chain", (function () {
  var W = 640, H = 250, A = 322, B = 492, X0 = 10, X1 = 630, Y0 = 120;
  var SUN = 330 + 3 + 1 / 20, MOON = 60 + 5 + 1 / 6, MOON2 = 60 + 5 + 1 / 3, REG = MOON2 + 57 + 1 / 6;
  var TRUE = 120.37 + (124.038 - 120.37) * (139 + 127.5) / (137.5 + 127.5);
  var TRUE_SUN = 333.769;    // the apparent Sun at 17.5 h on 23 February 139 at Alexandria (Meeus 1998, ch. 25)

  function f(x) { return Number(x).toFixed(2); }
  function X(l) { return X0 + (l - A) / (B - A) * (X1 - X0); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, a) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (a || "middle") + '">' + s +
      "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function head(x, y, dx, dy) {                          // a small arrow head at (x, y) along (dx, dy)
    var r = Math.sqrt(dx * dx + dy * dy), ux = dx / r, uy = dy / r, s = 6;
    return '<path class="vel" d="M' + f(x) + " " + f(y) + "L" + f(x - s * ux - 0.45 * s * uy) + " " +
      f(y - s * uy + 0.45 * s * ux) + "L" + f(x - s * ux + 0.45 * s * uy) + " " + f(y - s * uy - 0.45 * s * ux) + 'Z"/>';
  }
  function bow(x0, x1, h, words) {                       // the arc from x0 to x1, h px high, with its words on top
    var d = "", k, p, q, y;
    for (k = 0; k <= 40; k++) {
      p = Math.PI * k / 40;
      d += (k ? "L" : "M") + f(x0 + (x1 - x0) * (1 - Math.cos(p)) / 2) + " " + f(Y0 - 4 - h * Math.sin(p));
    }
    q = Math.PI * 39 / 40;
    y = Y0 - 4 - h * Math.sin(q);
    return '<path class="line" style="stroke-width:1" d="' + d + '"/>' +
      head(x1, Y0 - 4, x1 - (x0 + (x1 - x0) * (1 - Math.cos(q)) / 2), Y0 - 4 - y) +
      tx("lab", (x0 + x1) / 2, Y0 - 10 - h, words);
  }
  function wrap(l) { return ((l % 360) + 360) % 360; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var sun = SUN + v.d, moon = MOON + v.d, reg = REG + v.d;
      var say = Math.abs(v.d) < 1e-9 ? "ptolemy" : Math.abs(sun - TRUE_SUN) < 0.005 ? "truesun" : v.d > 0 ? "east" : "west";
      return { sun: wrap(sun), moon: wrap(moon), moon2: wrap(MOON2 + v.d), reg: wrap(reg), err: reg - TRUE,
               behind: TRUE - reg, dd: Math.abs(v.d), say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var xs = X(SUN + v.d), xm = X(MOON + 360 + v.d), xm2 = X(MOON2 + 360 + v.d), xr = X(REG + 360 + v.d);
      out.push(ln("axis", X(A + 2), Y0, X(B - 1), Y0), head(X(B - 1) + 4, Y0, 1, 0));
      [360, 390, 420, 450].forEach(function (l) {
        out.push(ln("tick", X(l), Y0 - 3, X(l), Y0 + 3), tx("num", X(l), Y0 + 16, String(l % 360) + "°"));
      });
      out.push(bow(xs, xm, 58, "92⅛° " + (vi ? "lúc" : "at") + " 5½ h"));
      out.push(bow(xm2, xr, 40, "57⅙° " + (vi ? "lúc" : "at") + " 6 h"));
      var xt = X(TRUE + 360);
      out.push(ln("ref", xt, Y0 + 6, xt, Y0 + 84), circ("dot-a", xt, Y0 + 88, 3.6));
      out.push('<circle class="body" cx="' + f(xs) + '" cy="' + f(Y0) + '" r="4.5"/>');
      out.push('<circle class="body" cx="' + f(xm) + '" cy="' + f(Y0) + '" r="3.6"/>');
      out.push('<circle class="body" cx="' + f(xr) + '" cy="' + f(Y0) + '" r="3.6"/>');
      [[xs, (vi ? "Mặt Trời, " : "Sun, ") + t.num(m.sun, 2) + "°", -14, "start"],
       [xm, (vi ? "Mặt Trăng, " : "Moon, ") + t.num(m.moon, 2) + "°", 0, "middle"],
       [xr, "Regulus, " + t.num(m.reg, 2) + "°", -4, "end"]].forEach(function (k) {
        out.push(ln("muted", k[0], Y0 + 6, k[0], Y0 + 40), tx("lab", k[0] + k[2], Y0 + 54, k[1], k[3]));
      });
      out.push(tx("lab", xm, Y0 + 72, (vi ? "sau đó " : "then ") + t.num(m.moon2, 2) + "°: +¼°, −1/12°"));
      out.push(tx("lab a", xt + 7, Y0 + 106, (vi ? "Regulus thực, " : "true Regulus, ") + t.num(TRUE, 2) + "°", "end"));
      return out.join("");
    },
  };
})());
