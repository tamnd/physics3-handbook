/* T1, chapter 7, fig:sdl-joined (a). The first half of the proof that the statements of Kelvin and Clausius are the
   same. An engine E takes 100 J from the hot reservoir, gives out 25 J of work and 75 J to the cold one. A machine C
   moves the 75 J back up to the hot reservoir and needs the work W_f for it. W_f = 0 is a machine against Clausius.
   The cold reservoir comes out even, and the pair turns 25 - W_f from the hot reservoir into work: for W_f < 25 J
   that is against Kelvin, at 25 J nothing happens, and above it the pair turns work into heat, which is allowed.
   The width of each band is in proportion to its energy, 0.4 px for each joule. */
phbFigure("sdl-joined", (function () {
  var W = 380, H = 232, YH = 44, YC = 186, CY = 115, RC = 24, XE = 120, XF = 250, S = 0.4;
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
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var net = 25 - v.wf, say;
      if (v.wf === 0) say = "clausius";
      else if (net > 0) say = "kelvin";
      else if (net === 0) say = "even";
      else say = "allowed";
      return { net: net, hot: 75 + v.wf, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var fe = Math.min(v.wf, 25), out1 = Math.max(m.net, 0), in1 = Math.max(-m.net, 0);
      out.push('<rect class="body" x="40" y="12" width="300" height="' + (YH - 12) + '"/>');
      out.push('<rect class="body" x="40" y="' + YC + '" width="300" height="' + (H - 12 - YC) + '"/>');
      out.push(tx("lab", 50, 32, vi ? "nguồn nóng" : "hot reservoir", "start"));
      out.push(tx("lab", 50, YC + 22, vi ? "nguồn lạnh" : "cold reservoir", "start"));
      // E: 100 J down, 75 J down to the cold side
      out.push(vband("soft", XE, YH, CY - RC + 4, S * 100));
      out.push(vband("fill-grid", XE, CY + RC - 4, YC, S * 75));
      out.push(tx("lab", XE - S * 50 - 8, (YH + CY - RC) / 2 + 4, "100 J", "end"));
      out.push(tx("lab", XE - S * 37.5 - 8, (CY + RC + YC) / 2 + 4, "75 J", "end"));
      // C: 75 J up from the cold side, 75 + W_f up to the hot side
      out.push(vband("fill-grid", XF, YC, CY + RC - 4, S * 75));
      out.push(vband("soft", XF, CY - RC + 4, YH, S * m.hot));
      out.push(tx("lab", XF + S * 37.5 + 8, (CY + RC + YC) / 2 + 4, "75 J", "start"));
      out.push(tx("lab", XF + S * m.hot / 2 + 8, (YH + CY - RC) / 2 + 4, t.num(m.hot, 0) + " J", "start"));
      // the work: from E to C, the rest out to the left, or extra in from the right
      if (fe > 0) out.push(hband("fill-a", XE + RC - 4, XF - RC + 4, CY, S * fe));
      if (fe > 0) out.push(tx("lab a", (XE + XF) / 2, CY - S * fe / 2 - 7, it("W") + "<tspan class=\"sub\" dy=\"2\">f</tspan><tspan dy=\"-2\"> = " + t.num(fe, 0) + " J</tspan>"));
      if (out1 > 0) out.push(hband("fill-a", XE - RC + 4, 30, CY, S * out1));
      if (out1 > 0) out.push(tx("lab a", 34, CY + S * out1 / 2 + 16, t.num(out1, 0) + " J", "start"));
      if (in1 > 0) out.push(hband("fill-a", 350, XF + RC - 4, CY, S * in1));
      if (in1 > 0) out.push(tx("lab a", 346, CY + S * in1 / 2 + 16, t.num(in1, 0) + " J", "end"));
      out.push('<circle class="body" cx="' + XE + '" cy="' + CY + '" r="' + RC + '"/>');
      out.push('<circle class="body" cx="' + XF + '" cy="' + CY + '" r="' + RC + '"/>');
      out.push(tx("lab", XE, CY + 4, "E"));
      out.push(tx("lab", XF, CY + 4, "C"));
      return out.join("");
    },
  };
})());
