/* T1, chapter 7, fig:sdl-theorem. Carnot's theorem between 400 K and 300 K, where a reversible engine R has
   eta_R = 0.25. An engine X of efficiency eta_X takes 100 J, gives out 100 eta_X of work and the rest to the cold
   reservoir. Its work runs R backward, which then gives 400 eta_X to the hot reservoir and takes 300 eta_X from the
   cold one. The pair gives the hot reservoir 400 eta_X - 100 J and takes as much from the cold one, with no work.
   That is positive, against Clausius, when eta_X > 0.25 (thm:sdl-carnot). At eta_X = 0.30 the bands are those of
   the still picture figs/T1/t1-07-theorem.py (a). The width of each band is 0.3 px for each joule. */
phbFigure("sdl-carnot-theorem", (function () {
  var W = 380, H = 232, YH = 44, YC = 186, CY = 115, RC = 24, XX = 110, XR = 250, S = 0.3;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts) {
    return '<polygon class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"/>';
  }
  // a broad arrow of width w along y from (x, y0) to (x, y1), up or down, with a head of length h
  function vband(c, x, y0, y1, w) {
    var s = y1 > y0 ? 1 : -1, h = Math.min(10, 0.4 * Math.abs(y1 - y0)), e = w / 2 + 4, yb = y1 - s * h;
    return poly(c, [[x - w / 2, y0], [x + w / 2, y0], [x + w / 2, yb], [x + e, yb], [x, y1], [x - e, yb],
      [x - w / 2, yb]]);
  }
  // a broad arrow of width w along x from (x0, y) to (x1, y), left or right
  function hband(c, x0, x1, y, w) {
    var s = x1 > x0 ? 1 : -1, h = Math.min(10, 0.4 * Math.abs(x1 - x0)), e = w / 2 + 4, xb = x1 - s * h;
    return poly(c, [[x0, y - w / 2], [xb, y - w / 2], [xb, y - e], [x1, y], [xb, y + e], [xb, y + w / 2],
      [x0, y + w / 2]]);
  }
  function r6(x) { return Math.round(x * 1e6) / 1e6; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      // rounded to a millionth of a joule, so that 0.30 gives 30 J and not 30.000000000000004 J
      var w = r6(100 * v.eta), rh = r6(4 * w), rc = r6(rh - w), net = r6(rh - 100), say;
      if (Math.abs(net) < 0.5) say = "equal";
      else if (net > 0) say = "against";
      else say = "allowed";
      return { w: w, rh: rh, rc: rc, net: net, back: -net, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var qc = 100 - m.w;
      out.push('<rect class="body" x="30" y="12" width="320" height="' + (YH - 12) + '"/>');
      out.push('<rect class="body" x="30" y="' + YC + '" width="320" height="' + (H - 12 - YC) + '"/>');
      out.push(tx("lab", 40, 32, (vi ? "nguồn nóng" : "hot reservoir"), "start"));
      out.push(tx("lab", 340, 32, "400 K", "end"));
      out.push(tx("lab", 40, YC + 22, (vi ? "nguồn lạnh" : "cold reservoir"), "start"));
      out.push(tx("lab", 340, YC + 22, "300 K", "end"));
      out.push(vband("soft", XX, YH, CY - RC + 4, S * 100));
      out.push(vband("fill-grid", XX, CY + RC - 4, YC, S * qc));
      out.push(tx("lab", XX - 23, (YH + CY - RC) / 2 + 4, "100 J", "end"));
      out.push(tx("lab", XX - S * qc / 2 - 8, (CY + RC + YC) / 2 + 4, t.num(qc, 0) + " J", "end"));
      out.push(hband("fill-a", XX + RC - 4, XR - RC + 4, CY, S * m.w));
      out.push(tx("lab a", (XX + XR) / 2, CY - S * m.w / 2 - 8, t.num(m.w, 0) + " J"));
      out.push(vband("fill-grid", XR, YC, CY + RC - 4, S * m.rc));
      out.push(vband("soft", XR, CY - RC + 4, YH, S * m.rh));
      out.push(tx("lab", XR + S * m.rc / 2 + 8, (CY + RC + YC) / 2 + 4, t.num(m.rc, 0) + " J", "start"));
      out.push(tx("lab", XR + S * m.rh / 2 + 8, (YH + CY - RC) / 2 + 4, t.num(m.rh, 0) + " J", "start"));
      out.push('<circle class="body" cx="' + XX + '" cy="' + CY + '" r="' + RC + '"/>');
      out.push('<circle class="body" cx="' + XR + '" cy="' + CY + '" r="' + RC + '"/>');
      out.push(tx("lab", XX, CY + 4, "X"));
      out.push(tx("lab", XR, CY + 4, "R"));
      out.push(tx("lab", W - 8, CY - 30, it("η") + '<tspan class="sub" dy="2">X</tspan><tspan dy="-2"> = ' + t.num(v.eta, 2) + "</tspan>", "end"));
      out.push(tx("lab", W - 8, CY - 12, it("η") + '<tspan class="sub" dy="2">R</tspan><tspan dy="-2"> = 0.25</tspan>'.replace("0.25", t.num(0.25, 2)), "end"));
      return out.join("");
    },
  };
})());
