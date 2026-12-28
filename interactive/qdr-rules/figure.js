/* Chapter 5, fig:qdr-errors. The trapezoid rule and Simpson's rule for the integral of sin over [0, pi] = 2, with n
   panels set by the slider from 2 to 32 (sec:qdr-gauss). The arch is sin x, the accent chords are the trapezoid
   rule, and the shaded slivers between the chords and the arch are its error. The rules are computed in the browser
   as Trapezoid and Simpson of examples/F5/quad compute them, so the last bits can differ from the Go output, since the
   browser has its own sine. The readout gives the number of correct digits of each rule, -lg(|error|/2). */
phbFigure("qdr-rules", (function () {
  var W = 400, H = 300, XL = 40, XR = 380, YT = 34, YB = 190;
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
  function X(x) { return XL + x / Math.PI * (XR - XL); }
  function Y(y) { return YB - y * (YB - YT); }
  function trapezoid(n) {
    var h = Math.PI / n, s = (Math.sin(0) + Math.sin(Math.PI)) / 2, i;
    for (i = 1; i < n; i++) s += Math.sin(i * h);
    return h * s;
  }
  function simpson(n) {
    var h = Math.PI / n, s = Math.sin(0) + Math.sin(Math.PI), i;
    for (i = 1; i < n; i++) s += (i % 2 ? 4 : 2) * Math.sin(i * h);
    return h * s / 3;
  }
  function digits(e) { return -Math.log10(Math.abs(e) / 2); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = 2 * Math.round(Math.max(2, Math.min(32, Number(v.n))) / 2), et = trapezoid(n) - 2,
        es = simpson(n) - 2, say;
      if (n <= 4) say = "coarse";
      else if (n <= 12) say = "mid";
      else say = "fine";
      // the digits are rounded to one decimal, as the readout shows them
      return { n: n, et: et, es: es, dt: Math.round(10 * digits(et)) / 10, ds: Math.round(10 * digits(es)) / 10,
        say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], h = Math.PI / m.n, k, j, x, pts, arch = [];
      function sn(z, d) { return (z < 0 ? "\u2212" : "") + t.num(Math.abs(z), d); }
      function sci(z) {
        var e = Math.floor(Math.log10(Math.abs(z))), a = Math.abs(z) / Math.pow(10, e);
        if (a >= 9.995) { a /= 10; e += 1; }
        return (z < 0 ? "\u2212" : "") + t.num(a, 2) + " \u00d7 10" + sup(sn(e, 0));
      }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 16, vi ? "Quy tắc hình thang cho tích phân của sin x từ 0 đến π" :
        "The trapezoid rule for the integral of sin x from 0 to π", "start"));
      // the slivers between the chords and the arch, then the arch and the chords
      for (k = 0; k < m.n; k++) {
        pts = [];
        for (j = 0; j <= 12; j++) {
          x = (k + j / 12) * h;
          pts.push(f(X(x)) + "," + f(Y(Math.sin(x))));
        }
        out.push('<polygon class="fill-soft" points="' + pts.join(" ") + '"/>');
      }
      for (j = 0; j <= 200; j++) arch.push(f(X(j * Math.PI / 200)) + "," + f(Y(Math.sin(j * Math.PI / 200))));
      out.push(ln("axis", XL, YB, XR + 8, YB), ln("axis", XL, YB, XL, YT - 8));
      out.push('<polyline class="line" points="' + arch.join(" ") + '"/>');
      for (k = 0; k < m.n; k++) out.push(ln("path", X(k * h), Y(Math.sin(k * h)), X((k + 1) * h),
        Y(Math.sin((k + 1) * h))));
      for (k = 0; k <= m.n; k++) {
        out.push('<circle class="dot" cx="' + f(X(k * h)) + '" cy="' + f(Y(Math.sin(k * h))) + '" r="2.2"/>');
      }
      out.push(ln("tick", X(Math.PI / 2), YB, X(Math.PI / 2), YB + 4), ln("tick", X(Math.PI), YB, X(Math.PI), YB + 4));
      out.push(tx("num", XL, YB + 15, t.num(0, 0)), tx("num", X(Math.PI / 2), YB + 15, "π/2"),
        tx("num", X(Math.PI), YB + 15, "π"));
      out.push(ln("tick", XL - 4, Y(1), XL, Y(1)), tx("num", XL - 6, Y(1) + 4, t.num(1, 0), "end"));
      out.push(tx("lab", XR + 8, YB - 6, it("x"), "end"), tx("lab", XL + 6, YT - 4, it("y"), "start"));
      out.push(tx("num", 8, 228, it("n") + " = " + t.num(m.n, 0) + (vi ? " khoảng, " : " panels, ") +
        t.num(m.n + 1, 0) + (vi ? " giá trị của sin" : " values of sin"), "start"));
      out.push(tx("num", 8, 245, (vi ? "Hình thang: sai số " : "Trapezoid: error ") + sci(m.et) +
        (vi ? ", khoảng " : ", about ") + t.num(m.dt, 1) + (vi ? " chữ số đúng" : " correct digits"), "start"));
      out.push(tx("num", 8, 262, "Simpson: " + (vi ? "sai số " : "error ") + sci(m.es) +
        (vi ? ", khoảng " : ", about ") + t.num(m.ds, 1) + (vi ? " chữ số đúng" : " correct digits"), "start"));
      out.push(tx("num", 8, 279, vi ? "Phần tô: sai số của quy tắc hình thang" :
        "Shaded: the error of the trapezoid rule", "start"));
      return out.join("");
    },
  };
})());
