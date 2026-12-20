/* M2, chapter 3, fig:rsn-sharp-slow. Sharp means slow. (a) The mean power of the driven oscillator over its value at
   resonance, (u/Q)^2 / ((1 - u^2)^2 + (u/Q)^2) with u = omega/omega0 (@eq:rsn-power). It falls to one half at
   u = sqrt(1 + 1/4Q^2) -+ 1/2Q, which are exactly 1/Q apart (@eq:rsn-width). (b) The envelope of the motion from rest
   with the drive at omega0, over the steady amplitude: 1 - exp(-gamma t/2) = 1 - exp(-pi t/(Q T0)) (@eq:rsn-buildup),
   which reaches 1 - 1/e = 63 percent at t = 2Q/omega0 = (Q/pi) T0 (@eq:rsn-rise-time). The grey curves are the two of
   the still picture, figs/M2/m2-03-sharp-slow.py (Q = 5 and Q = 20); at the start value, Q = 5, the red curve is the
   first of them. The live curve marks its width at half power in (a) and its 63 percent time in (b). A legend at the
   bottom right of (b) names the live curve and the grey ones; the dashed line of a late 63 percent time stops above
   it. */
phbFigure("rsn-power", (function () {
  var REFS = [5, 20];
  var W = 340, H = 186, PW = 128, AX = 36, BX = 204, YT = 22, YB = 146, UL = 0.7, UH = 1.3, TM = 15;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function dot(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function pw(u, q) { var a = (u / q) * (u / q); return a / ((1 - u * u) * (1 - u * u) + a); }
  function env(tt, q) { return 1 - Math.exp(-Math.PI * tt / q); }
  function XA(u) { return AX + PW * (u - UL) / (UH - UL); }
  function XB(tt) { return BX + PW * tt / TM; }
  function Y(s) { return YB - (YB - YT) * s / 1.1; }
  function power(c, q) {
    var pts = [], k;
    for (k = 0; k <= 600; k++) { var u = UL + (UH - UL) * k / 600; pts.push(f(XA(u)) + "," + f(Y(pw(u, q)))); }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  function grow(c, q) {
    var pts = [], k;
    for (k = 0; k <= 150; k++) { var tt = TM * k / 150; pts.push(f(XB(tt)) + "," + f(Y(env(tt, q)))); }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  function qname(q) { return '<tspan class="it">Q</tspan> = ' + q; }
  function sub(s, b) { return '<tspan class="it">' + s + '</tspan><tspan class="sub" dy="3">' + b + '</tspan>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = Math.sqrt(1 + 1 / (4 * v.Q * v.Q));
      return { lo: r - 0.5 / v.Q, hi: r + 0.5 / v.Q, width: 1 / v.Q, t63: v.Q / Math.PI, say: "rule" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, E = 1 - Math.exp(-1);
      // (a) the power curves
      [0.7, 0.85, 1, 1.15, 1.3].forEach(function (u) {
        out.push(ln("grid", XA(u), Y(0), XA(u), Y(1.1)), tx("num", XA(u), YB + 13, t.num(u, u === 1 ? 0 : 2)));
      });
      [0.5, 1].forEach(function (s) {
        out.push(ln("grid", XA(UL), Y(s), XA(UH), Y(s)), tx("num", AX - 4, Y(s) + 3.5, t.num(s, s === 1 ? 0 : 1), "end"));
      });
      out.push(tx("num", AX - 4, Y(0) + 3.5, "0", "end"));
      out.push(ln("axis", XA(UL), Y(0), XA(UH), Y(0)), ln("axis", XA(UL), Y(0), XA(UL), Y(1.1)));
      out.push(tx("lab", AX + 2, 12, '⟨<tspan class="it">P</tspan>⟩/' + sub("P", "max"), "start"));
      out.push(tx("lab", XA(UH), YB + 30, '<tspan class="it">ω</tspan>/' + sub("ω", "0"), "end"));
      // (b) the envelopes
      [5, 10, 15].forEach(function (tt) { out.push(ln("grid", XB(tt), Y(0), XB(tt), Y(1.1))); });
      [0, 5, 10, 15].forEach(function (tt) { out.push(tx("num", XB(tt), YB + 13, String(tt))); });
      out.push(ln("grid", XB(0), Y(1), XB(TM), Y(1)), tx("num", BX - 4, Y(1) + 3.5, "1", "end"));
      out.push(tx("num", BX - 4, Y(E) + 3.5, t.num(E, 2), "end"), tx("num", BX - 4, Y(0) + 3.5, "0", "end"));
      out.push(ln("axis", XB(0), Y(0), XB(TM), Y(0)), ln("axis", XB(0), Y(0), XB(0), Y(1.1)));
      out.push(tx("lab", BX + 2, 12, t.lang === "vi" ? "đường bao/<tspan class=\"it\">A</tspan>" :
        "envelope/<tspan class=\"it\">A</tspan>", "start"));
      out.push(tx("lab", XB(TM), YB + 30, '<tspan class="it">t</tspan>/' + sub("T", "0"), "end"));
      // the grey curves of the still picture, with their 63 percent dots
      var refs = REFS.filter(function (q) { return q !== v.Q; });
      refs.forEach(function (q) {
        out.push(power("muted", q), grow("muted", q));
        out.push(dot("fill-ink", XB(q / Math.PI), Y(E), 1.8));
      });
      // the live curves, the width at half power and the time to 63 percent
      out.push(power("path", v.Q), grow("path", v.Q));
      var xl = Math.max(XA(UL), XA(m.lo)), xh = Math.min(XA(UH), XA(m.hi));
      out.push(ln("ref", xl, Y(0.5), xh, Y(0.5)));
      if (m.lo > UL) out.push(dot("dot-a", XA(m.lo), Y(0.5), 2.4));
      if (m.hi < UH) out.push(dot("dot-a", XA(m.hi), Y(0.5), 2.4));
      // the legend at the bottom right of (b), where no curve with Q up to 40 passes: the live curve first
      var names = [v.Q].concat(refs), LY = 0.36;
      if (m.t63 <= TM) {
        out.push(ln("ref", XB(m.t63), Y(m.t63 >= 9 ? LY : 0), XB(m.t63), Y(E)), dot("dot-a", XB(m.t63), Y(E), 2.6));
      }
      names.forEach(function (q, i) {
        var y = Y(LY) + 12 + 12 * i, live = q === v.Q;
        out.push(ln(live ? "path" : "muted", XB(9.6), y - 3.5, XB(11.2), y - 3.5));
        out.push(tx(live ? "num a" : "num", XB(11.5), y, qname(q), "start"));
      });
      return out.join("");
    },
  };
})());
