/* Q1, chapter 12, fig:wpk-spreading. You pick a body (1 an electron, 2 a neutron, 3 a grain of dust of 1e-15 kg, as
   in ex:wpk-doubling), its starting width sigma0, as log10 of sigma0 in metres from -11 to -5, and the time t in units
   of tau, from 0 to 4. The model uses eq:wpk-spreading: tau = 2 m sigma0^2/hbar, lgtau = log10 of tau in seconds, and
   wr = sigma/sigma0 = sqrt(1 + (t/tau)^2). In units of sigma0 the curve depends on t/tau alone, so the figure draws
   the density sigma0 |psi|^2 = exp(-u^2/(2 wr^2))/(sqrt(2 pi) wr) against u = x/sigma0 for the chosen time, over the
   grey curves of the still at 0, tau, 2 tau, 3 tau and 4 tau; the body and sigma0 set only the time scale tau, which
   the text gives. The packet has doubled at t = sqrt(3) tau, eq:wpk-doubling. The constants are the CODATA 2022 values:
   hbar = 1.054571817e-34 J s, m_e = 9.1093837139e-31 kg, m_n = 1.67492750056e-27 kg. */
phbFigure("wpk-spread", (function () {
  var HB = 1.054571817e-34, MASS = [0, 9.1093837139e-31, 1.67492750056e-27, 1e-15];
  var W = 440, H = 240, X0 = 40, X1 = 290, Y0 = 195, YT = 30, TOP = 0.42;
  var NAME = { en: ["", "electron", "neutron", "grain of dust"], vi: ["", "electron", "neutron", "hạt bụi"] };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function sup(s) { return '<tspan class="sup" dy="-5">' + s + '</tspan><tspan dy="5">\u200b</tspan>'; }
  function PX(u) { return X0 + (u + 10) / 20 * (X1 - X0); }
  function PY(d) { return Y0 - d / TOP * (Y0 - YT); }
  function curve(c, s) {
    var pts = [], i, u;
    for (i = 0; i <= 400; i += 1) {
      u = -10 + 20 * i / 400;
      pts.push(f(PX(u)) + "," + f(PY(Math.exp(-u * u / (2 * s * s)) / (Math.sqrt(2 * Math.PI) * s))));
    }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  function sci(x, t) {
    var ex = Math.floor(Math.log10(x)), man = x / Math.pow(10, ex);
    if (man >= 9.995) { man /= 10; ex += 1; }
    return t.num(man, 2) + " × 10" + sup(t.num(ex, 0).replace("-", "\u2212"));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s0 = Math.pow(10, v.lgs), tau = 2 * MASS[v.kind] * s0 * s0 / HB, wr = Math.sqrt(1 + v.t * v.t);
      return { tau: tau, lgtau: Math.log10(tau), wr: wr, t2: Math.sqrt(3) * tau,
        say: v.t === 0 ? "start" : (wr < 2 ? "early" : "doubled") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var n, x0 = 300;
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, YT - 8));
      [-10, -5, 0, 5, 10].forEach(function (u) {
        out.push(ln("tick", PX(u), Y0, PX(u), Y0 + 4), tx("num", PX(u), Y0 + 16, t.num(u, 0).replace("-", "\u2212")));
      });
      [0, 0.2, 0.4].forEach(function (d) {
        out.push(ln("tick", X0 - 4, PY(d), X0, PY(d)), tx("num", X0 - 7, PY(d) + 3.5, t.num(d, d === 0 ? 0 : 1), "end"));
      });
      out.push(tx("num", X1, Y0 + 34, it("x") + "/" + it("σ") + sub("0"), "end"));
      out.push(tx("num", X0 + 6, YT - 6, it("σ") + sub("0") + "|" + it("ψ") + "|" + sup("2"), "start"));
      // the still: the packet at 0, tau, 2 tau, 3 tau and 4 tau, in grey
      for (n = 0; n <= 4; n += 1) out.push(curve("muted", Math.sqrt(1 + n * n)));
      out.push(curve("path", m.wr));
      // the body and its time scale
      out.push(tx("lab", x0, 50, NAME[vi ? "vi" : "en"][v.kind], "start"));
      out.push(tx("lab", x0, 70, it("σ") + sub("0") + " = " + sci(Math.pow(10, v.lgs), t) + " m", "start"));
      out.push(tx("lab", x0, 90, it("τ") + " = " + sci(m.tau, t) + " s", "start"));
      out.push(tx("lab a", x0, 120, it("t") + " = " + t.num(v.t, 2) + " " + it("τ"), "start"));
      out.push(tx("lab a", x0, 140, it("σ") + " = " + t.num(m.wr, 2) + " " + it("σ") + sub("0"), "start"));
      return out.join("");
    },
  };
})());
