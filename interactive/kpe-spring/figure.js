/* S15, chapter 3, fig:kpe-launcher (04-kpe-springs.md). The level toy launcher of ex:kpe-launcher: a spring of
   k = 400 N/m squashed by x behind a ball of m = 50 g. The spring stores U_s = k x^2 / 2 (eq:kpe-spring); with the
   spring's own mass, the friction in the tube and the change of height left out, all of it becomes the kinetic
   energy of the ball, which leaves at v = sqrt(2 U_s / m). The drawing is the still figs/S15/s15-03-launcher.py,
   not to scale. (a) before: the tube on the table, closed on the left by a hatched plate, with the spring squashed
   by x from its natural length (the dotted line), 9 px per cm, the ball against it and the catch in front of it; x is
   marked above the tube. (b) after: the spring is back at its natural length, and the ball has left the tube with
   the speed v, an open arrow of 6 px per m/s. With no compression the ball stays where it was, in the tube, and has
   no arrow. Under each panel stand the bars of K and U_s on one scale, 80 px per joule, with the scale in joules on
   the left; a bar of zero is not drawn, but it keeps its name. A thin dashed line joins the top of U_s before to the
   top of K after, which have the same height. The bar colours are those of BAR_COLORS in figs/S15/_s15_03a.py, put
   in the colours of the page that the chapter 2 figures use: K in the accent (rose in the stills), U_s hatched in
   grey (purple in the stills). */
phbFigure("kpe-spring", (function () {
  var M = 0.05, K = 400, MG = 50, TOL = 1e-9;
  var SW = 560, SH = 320, YA = 80, R = 12, TH = 15, L = 190, NAT = 136, KC = 9, KV = 6;
  var X0 = [34, 279], Y0 = 290, KE = 80, BW = 26, GAP = 14, CX = [135, 380], AX = 74;
  var WORDS = { before: ["before", "trước"], after: ["after", "sau"] };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function poly(c, p, extra) {
    return '<polygon class="' + c + '" points="' + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  function line(c, p) {
    return '<polyline class="' + c + '" points="' + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '"/>';
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sym(s, i) {
    return '<tspan class="it">' + s + '</tspan><tspan class="sub" dy="3">' + i + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  var DOT = ' style="stroke-dasharray:1.5 2.5"', DASH = ' style="stroke-dasharray:3 3"', THIN = ' style="stroke-width:1"';
  // the open arrow of a velocity, as in the still: an outline in ink with a white inside
  function openArrow(x1, x2, y) {
    var n = x2 - x1;
    if (n < 0.5) return "";
    var h = Math.min(10, n), w = 2.6, hw = 6.5, bx = x2 - h;
    return poly("body", [[x1, y - w], [bx, y - w], [bx, y - hw], [x2, y], [bx, y + hw], [bx, y + w], [x1, y + w]],
      ' style="stroke-width:1.2"');
  }
  // a bar from the base line up to the height h: K in the accent, U_s hatched in grey
  function bar(key, x, h) {
    if (h < 0.5) return "";
    if (key === "K") return rect("soft", x, Y0 - h, BW, h);
    var s = rect("body", x, Y0 - h, BW, h, THIN), c;
    for (c = -h + 3; c < BW; c += 6) {
      var t0 = Math.max(0, -c), t1 = Math.min(h, BW - c);
      if (t1 - t0 > 0.5) s += ln("muted", x + c + t0, Y0 - t0, x + c + t1, Y0 - t1);
    }
    return s + rect("body", x, Y0 - h, BW, h, ' style="stroke-width:1;fill:none"');
  }
  // the tube, the plate, the table and the spring of a panel, with the end of the spring at xe
  function launcher(x0, xe) {
    var s = ln("line", x0 - 12, YA + TH + 3, x0 + L + 34, YA + TH + 3), k;
    s += ln("line", x0, YA - TH - 6, x0, YA + TH + 3);
    for (k = 0; k < 5; k++) s += ln("tick", x0, YA - TH - 4 + 8 * k, x0 - 6, YA - TH + 2 + 8 * k);
    s += ln("line", x0, YA - TH, x0 + L, YA - TH) + ln("line", x0, YA + TH, x0 + L, YA + TH);
    var a = x0 + 6, b = xe - 6, N = 14, pts = [[x0, YA], [a, YA]];
    for (k = 0; k < N; k++) pts.push([a + (k + 0.5) * (b - a) / N, YA + (k % 2 ? 9 : -9)]);
    pts.push([b, YA], [xe, YA]);
    s += line("line", pts);
    // the natural length, dotted, up to the measure of x
    s += ln("muted", x0 + NAT, YA + TH + 1, x0 + NAT, YA - TH - 17, DOT);
    return s;
  }

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var x = v.xc / 100, Us = 0.5 * K * x * x, say;
      if (v.xc <= TOL) say = "zero";
      else if (Math.abs(v.xc - 5) < TOL) say = "example";
      else if (Math.abs(v.xc - 10) < TOL) say = "double";
      else say = "squash";
      return { x: x, Us: Us, K: Us, v: Math.sqrt(2 * Us / M), k: K, mg: MG, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'], k;
      var vi = t.lang === "vi" ? 1 : 0, on = v.xc > TOL;
      var xa = X0[0] + NAT - KC * v.xc, xb = X0[1] + NAT;
      // (a) before: the squashed spring, the ball, the catch and the measure of x
      out.push(tx("lab", X0[0] - 12, 22, "(a) " + WORDS.before[vi]));
      out.push(launcher(X0[0], xa));
      out.push(circ("body", xa + R, YA, R));
      out.push(rect("ground", xa + 2 * R + 2, YA - TH, 5, TH - 1));
      if (on) {
        var yd = YA - TH - 12;
        out.push(ln("muted", xa, yd, X0[0] + NAT, yd), ln("muted", xa, yd - 4, xa, yd + 4));
        out.push(ln("muted", X0[0] + NAT, yd - 4, X0[0] + NAT, yd + 4));
        // a short measure has its x on the left, clear of the dotted line
        if (X0[0] + NAT - xa >= 16) out.push(tx("lab", (xa + X0[0] + NAT) / 2, yd - 6, it("x"), "middle"));
        else out.push(tx("lab", xa - 5, yd + 4, it("x"), "end"));
      }
      // (b) after: the spring at its natural length, the ball out of the tube with its speed
      out.push(tx("lab", X0[1] - 12, 22, "(b) " + WORDS.after[vi]));
      out.push(launcher(X0[1], xb));
      if (on) {
        var bx = X0[1] + L + 14, ae = bx + R + 4 + KV * m.v;
        out.push(circ("body", bx, YA, R), openArrow(bx + R + 4, ae, YA));
        out.push(tx("lab", Math.max((bx + R + 4 + ae) / 2, bx + R + 6), YA - 11, it("v"), "middle"));
      } else {
        out.push(circ("body", xb + R, YA, R));
      }
      // the spring and the ball, top right
      out.push(tx("lab", SW - 10, 22, it("k") + " = " + t.num(K, 0) + " N/m, " + it("m") + " = " + t.num(MG, 0) + " g", "end"));
      // the scale of the bars in joules
      out.push(ln("axis", AX, Y0, AX, Y0 - KE * 2 - 6));
      for (k = 0; k <= 4; k++) {
        out.push(ln("tick", AX - 4, Y0 - KE * 0.5 * k, AX, Y0 - KE * 0.5 * k));
        out.push(tx("num", AX - 7, Y0 - KE * 0.5 * k + 4, t.num(0.5 * k, k ? 1 : 0), "end"));
      }
      out.push(tx("num", AX, Y0 - KE * 2 - 12, "(J)", "middle"));
      // the bars before and after, on one base line, with a dashed line between the groups
      var vals = [{ K: 0, Us: m.Us }, { K: m.K, Us: 0 }];
      [0, 1].forEach(function (i) {
        var x = CX[i] - BW - GAP / 2;
        ["K", "Us"].forEach(function (key, j) {
          var bx = x + j * (BW + GAP);
          out.push(bar(key, bx, KE * vals[i][key]));
          out.push(tx(key === "K" ? "lab a" : "lab", bx + BW / 2, Y0 + 15, key === "K" ? it("K") : sym("U", "s"), "middle"));
        });
      });
      out.push(ln("line", AX + 12, Y0, CX[1] + BW + GAP / 2 + 12, Y0));
      out.push(ln("muted", (CX[0] + CX[1]) / 2, Y0 - 14, (CX[0] + CX[1]) / 2, Y0 + 20, DASH));
      // the same height before and after
      if (KE * m.Us >= 3) {
        var yh = Y0 - KE * m.Us;
        out.push(ln("ref", CX[0] + GAP / 2 + BW + 3, yh, CX[1] - GAP / 2 - BW - 3, yh));
      }
      return out.join("");
    }
  };
})());
