/* Chapter 4, fig:drv-best-step. The error of the forward and the central difference of sin at 1 against the step h,
   on log scales, with h = 10^lgh set by the slider from 10^-16 to 1 (sec:drv-best-step). The solid lines are the
   bounds of the section: h|f''|/2 + 2u|f|/h for the forward difference (ink) and h^2|f'''|/6 + u|f|/h for the central
   one (accent), with u = 2^-53, f = sin 1, |f''| = sin 1 and |f'''| = cos 1. The dashed lines are their two parts,
   truncation and round-off. The dots are the errors of the two differences computed in the browser at the steps
   10^(-k/2), k = 0, ..., 30, in the way of Forward and Central of examples/F5/diff; they can differ in the last bits
   from the Go output, since the browser has its own sine. The vertical line marks the step of the slider, and the
   readout gives the number of correct digits that each bound allows, -lg(bound/cos 1), not below 0. */
phbFigure("drv-best-step", (function () {
  var W = 400, H = 330, XL = 46, XR = 384, YT = 30, YB = 214, U = Math.pow(2, -53);
  var S = Math.sin(1), C = Math.cos(1), LHF = Math.log10(2 * Math.sqrt(U)), LHC = Math.log10(Math.cbrt(3 * U * S / C));
  var dots = null;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-5">' + s + '</tspan><tspan dy="5">\u200a</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function clamp(x, lo, hi) { return Math.max(lo, Math.min(hi, x)); }
  function X(l) { return XL + (l + 16) / 16 * (XR - XL); }
  function Y(l) { return YB - (clamp(l, -16, 0) + 16) / 16 * (YB - YT); }
  function bf(h) { return h * S / 2 + 2 * U * S / h; }
  function bc(h) { return h * h * C / 6 + U * S / h; }
  function digits(e) { return Math.max(0, -Math.log10(e / C)); }
  // the computed errors, as in diff.go: divide by the step between the floats used
  function errors() {
    var out = [], k, h, xp, xm;
    for (k = 0; k <= 30; k++) {
      h = Math.pow(10, -k / 2); xp = 1 + h; xm = 1 - h;
      out.push({ l: -k / 2, f: Math.abs((Math.sin(xp) - S) / (xp - 1) - C),
                 c: Math.abs((Math.sin(xp) - Math.sin(xm)) / (xp - xm) - C) });
    }
    return out;
  }
  function curve(c, g, l0, l1) {
    var pts = [], i, l, e;
    for (i = 0; i <= 160; i++) {
      l = l0 + (l1 - l0) * i / 160; e = Math.log10(g(Math.pow(10, l)));
      if (e >= -16 && e <= 0) pts.push(f(X(l)) + "," + f(Y(e)));
    }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var l = clamp(Number(v.lgh), -16, 0), h = Math.pow(10, l), ef = bf(h), ec = bc(h), say;
      if (l > LHC + 0.5) say = "big";
      else if (l >= LHC - 0.5) say = "best";
      else if (l > LHF + 0.5) say = "mid";
      else if (l >= LHF - 0.5) say = "fbest";
      else say = "small";
      // the digits are rounded to one decimal, as the readout shows them
      return { l: l, ef: ef, ec: ec, df: Math.round(10 * digits(ef)) / 10, dc: Math.round(10 * digits(ec)) / 10,
        say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [];
      function sn(z, d) { return (z < 0 ? "\u2212" : "") + t.num(Math.abs(z), d); }
      function sci(z) {
        var e = Math.floor(Math.log10(z)), a = z / Math.pow(10, e);
        if (a >= 9.95) { a /= 10; e += 1; }
        return t.num(a, 1) + " \u00d7 10" + sup(sn(e, 0));
      }
      if (dots === null) dots = errors();
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 16, (vi ? "Sai số của sai phân, hàm sin tại 1" : "The error of a difference of sin at 1"),
        "start"));
      out.push(ln("axis", XL, YB, XR, YB), ln("axis", XL, YB, XL, YT - 4));
      [-16, -12, -8, -4, 0].forEach(function (u) {
        out.push(ln("tick", X(u), YB, X(u), YB + 4), tx("num", X(u), YB + 15, u === 0 ? "1" : "10" + sup(sn(u, 0))));
        out.push(ln("tick", XL - 4, Y(u), XL, Y(u)), tx("num", XL - 6, Y(u) + 4, u === 0 ? "1" : "10" + sup(sn(u, 0)),
          "end"));
      });
      out.push(tx("lab", XR, YB + 30, it("h"), "end"), tx("lab", XL + 6, YT + 2, vi ? "sai số" : "error", "start"));
      // the parts of the bounds, dashed, and the bounds, solid
      out.push(curve("alt", function (h) { return h * S / 2; }, -16, 0));
      out.push(curve("alt", function (h) { return h * h * C / 6; }, -16, 0));
      out.push(curve("alt", function (h) { return 2 * U * S / h; }, -16, 0));
      out.push(curve("alt", function (h) { return U * S / h; }, -16, 0));
      out.push(curve("line", bf, -16, 0), curve("path", bc, -16, 0));
      dots.forEach(function (d) {
        if (d.f > 0) out.push('<circle class="dot" cx="' + f(X(d.l)) + '" cy="' + f(Y(Math.log10(d.f))) + '" r="2"/>');
        if (d.c > 0) out.push('<circle class="dot-a" cx="' + f(X(d.l)) + '" cy="' + f(Y(Math.log10(d.c))) +
          '" r="2"/>');
      });
      out.push(tx("num", X(-1.2), Y(Math.log10(bf(Math.pow(10, -1.2)))) - 6, vi ? "tiến" : "forward", "end"));
      out.push(tx("num", X(-2.2), Y(Math.log10(bc(Math.pow(10, -2.2)))) + 14, vi ? "trung tâm" : "central", "start"));
      // the step of the slider
      out.push(ln("ref", X(m.l), YT, X(m.l), YB));
      out.push('<circle class="dot" cx="' + f(X(m.l)) + '" cy="' + f(Y(Math.log10(m.ef))) + '" r="3.6"/>');
      out.push('<circle class="dot-a" cx="' + f(X(m.l)) + '" cy="' + f(Y(Math.log10(m.ec))) + '" r="3.6"/>');
      out.push(tx("num", 8, 268, it("h") + " = " + sci(Math.pow(10, m.l)), "start"));
      out.push(tx("num", 8, 285, (vi ? "Sai phân tiến: cận " : "Forward difference: bound ") + sci(m.ef) +
        (vi ? ", khoảng " : ", about ") + t.num(m.df, 1) + (vi ? " chữ số đúng" : " correct digits"), "start"));
      out.push(tx("num", 8, 302, (vi ? "Sai phân trung tâm: cận " : "Central difference: bound ") + sci(m.ec) +
        (vi ? ", khoảng " : ", about ") + t.num(m.dc, 1) + (vi ? " chữ số đúng" : " correct digits"), "start"));
      out.push(tx("num", 8, 319, vi ? "Đường liền: cận; đường đứt: hai phần của nó; chấm: sai số tính được" :
        "Solid: the bounds; dashed: their parts; dots: the computed errors", "start"));
      return out.join("");
    },
  };
})());
