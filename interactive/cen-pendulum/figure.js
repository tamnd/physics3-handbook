/* S15, chapter 4, fig:cen-pendulum (03-cen-pendulum.md). The pendulum of ex:cen-pendulum (_s15_04a.py): a bob of
   m = 0.20 kg on a string of L = 1.00 m, let go from rest at 30 degrees from the vertical, at A, with the level of
   zero at B, its lowest point. Its height at the angle theta is h = L (1 - cos theta) (eq:cen-pendulum-height), so it
   starts with T = m g L (1 - cos 30) = 0.26286 J, all of it U_g. The slider n moves the bob through the swings, in
   half swings: in half swing k (from n = k to k + 1) the bob goes from one end of its swing to the other. The second
   slider f is the share of the mechanical energy E = K + U_g that friction and drag turn into thermal energy in each
   half swing, from 0 to 20 %. So the bob starts half swing k with E_k = T (1 - f)^k at its end angle theta_k, where
   m g L (1 - cos theta_k) = E_k. Within a half swing the loss is spread evenly over the arc, as F d grows in step
   with the distance: after the share u of the arc, E = E_k - u (E_k - E_k+1), and the bob is at the angle that has
   gone u of the way from -theta_k to theta_k+1 (the side changes with each half swing). Then U_g = m g h,
   K = E - U_g, E_th = T - E and v = sqrt(2 K / m). K is never negative, since 1 - cos theta is convex. The total
   K + U_g + E_th stays T. The drawing is the still figs/S15/s15-04-pendulum.py with one moment in place of three:
   left, the pendulum to scale, 200 px per metre, under a hatched ceiling, with the dashed arc of the first swing,
   faint bobs at A, B and C, the dashed line of the release height through A and C, the dashed level of zero through
   B, the bob at its place on a solid string, and its height h marked beside it. Right: the bars of K, U_g and E_th,
   570 px per joule, with the scale in joules and the dashed line of the total K + U_g + E_th. A bar of zero is not
   drawn, but it keeps its name. With no friction the bars at A, B and C have the head of the point. The bar colours
   are those of BAR_COLORS in figs/S15/_s15_03a.py, put in the colours of the page that the chapter 3 figures use:
   K in the accent (rose in the stills), U_g in the grey of the ground (blue in the stills) and E_th hatched in grey
   (amber in the stills), as kpe-spring draws its third store. */
phbFigure("cen-pendulum", (function () {
  var M = 0.2, L = 1, G = 9.81, TH0 = 30 * Math.PI / 180, N = 6, TOL = 1e-9;
  var T = M * G * L * (1 - Math.cos(TH0));
  var SW = 560, SH = 254, PX = 140, PY = 14, LP = 200, R = 9, FY = PY + LP;
  var AX = 318, BX = 336, BW = 34, GAP = 14, KE = 150 / T;
  var WORDS = { zero: ["level of zero", "mức không"] };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sym(s, i) {
    return '<tspan class="it">' + s + '</tspan><tspan class="sub" dy="3">' + i + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  var DASH = ' style="stroke-dasharray:3 3"', DOT = ' style="stroke-dasharray:1.5 2.5"', THIN = ' style="stroke-width:1"';
  // the end angle of a swing with the mechanical energy e
  function ang(e) { return Math.acos(Math.max(-1, 1 - e / (M * G * L))); }
  // the place of the bob at the angle a from the vertical (positive to the right)
  function bob(a) { return [PX + LP * Math.sin(a), PY + LP * Math.cos(a)]; }
  // a bar from the base line up to the height h: K in the accent, U_g in grey, E_th hatched in grey
  function bar(name, x, h) {
    if (h < 0.5) return "";
    if (name === "K") return rect("soft", x, FY - h, BW, h);
    if (name === "Ug") return rect("ground", x, FY - h, BW, h);
    var s = rect("body", x, FY - h, BW, h, THIN), c;
    for (c = -h + 3; c < BW; c += 6) {
      var t0 = Math.max(0, -c), t1 = Math.min(h, BW - c);
      if (t1 - t0 > 0.5) s += ln("muted", x + c + t0, FY - t0, x + c + t1, FY - t1);
    }
    return s + rect("body", x, FY - h, BW, h, ' style="stroke-width:1;fill:none"');
  }

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var fr = v.f / 100, k = Math.min(N, Math.floor(v.n + TOL)), u = Math.max(0, v.n - k), say;
      if (u < TOL) u = 0;
      var e0 = T * Math.pow(1 - fr, k), e1 = T * Math.pow(1 - fr, k + 1), a0 = ang(e0), a1 = ang(e1);
      var dir = k % 2 === 0 ? 1 : -1, th = dir * (-a0 + u * (a0 + a1)), E = e0 - u * (e0 - e1);
      var h = L * (1 - Math.cos(th)), Ug = M * G * h, K = u === 0 ? 0 : Math.max(0, E - Ug);   // at an end, K = 0
      if (v.f < TOL) {
        if (v.n < TOL) say = "release";
        else if (u === 0) say = "end";
        else if (Math.abs(u - 0.5) < TOL) say = "bottom";
        else say = "swing";
      } else {
        if (v.n < TOL) say = "release-f";
        else if (u === 0) say = "end-f";
        else say = "swing-f";
      }
      return { n: v.n, f: v.f, th: Math.abs(th) * 180 / Math.PI, side: th, h: h, Ug: Ug, K: K, E: E, Eth: T - E, tot: T,
        v: Math.sqrt(2 * K / M), say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'], k;
      var vi = t.lang === "vi" ? 1 : 0, pa = bob(-TH0), pb = bob(0), pc = bob(TH0), p = bob(m.side);
      // the ceiling, hatched above
      out.push(ln("line", PX - 40, PY, PX + 40, PY));
      for (k = 0; k < 8; k++) out.push(ln("tick", PX - 36 + 10 * k, PY, PX - 30 + 10 * k, PY - 6));
      // the arc of the first swing, the release height through A and C, and the level of zero through B
      out.push('<path class="muted" d="M' + f(pa[0]) + "," + f(pa[1]) + " A" + LP + "," + LP + " 0 0 0 " + f(pc[0]) + "," +
        f(pc[1]) + '"' + DASH + "/>");
      out.push(ln("muted", pa[0] - 22, pa[1], pc[0] + 22, pc[1], DASH));
      out.push(ln("muted", PX - 100, FY, PX + 122, FY, DASH));
      out.push(tx("lab", PX + 122, FY + 26, WORDS.zero[vi], "end"));
      // faint bobs at A, B and C, with their names
      [-TH0, 0, TH0].forEach(function (a) {
        var q = bob(a), s = (LP - R) / LP;
        out.push(ln("muted", PX, PY, PX + s * (q[0] - PX), PY + s * (q[1] - PY), DOT), circ("muted", q[0], q[1], R, DOT));
      });
      out.push(tx("lab", pa[0] - 12, pa[1] - 12, "A", "end"), tx("lab", pc[0] + 12, pc[1] - 12, "C"));
      out.push(tx("lab", pb[0], FY + R + 14, "B", "middle"));
      // the bob on its string
      out.push(ln("line", PX, PY, p[0], p[1]), circ("ground", p[0], p[1], R));
      // the height h of the bob, on its outer side
      var hp = FY - p[1];
      if (hp >= 6 && Math.abs(m.side) > TOL) {
        var sd = m.side > 0 ? 1 : -1, hx = p[0] + sd * (R + 8);
        out.push(ln("muted", hx, p[1], hx, FY), ln("muted", hx - 3, p[1], hx + 3, p[1]));
        out.push(tx("lab", hx + sd * 5, (p[1] + FY) / 2 + 4, it("h"), sd > 0 ? "start" : "end"));
      }
      // the scale of the bars in joules
      out.push(ln("axis", AX, FY, AX, FY - KE * 0.25 - 8));
      for (k = 0; k <= 5; k++) {
        out.push(ln("tick", AX - 4, FY - KE * 0.05 * k, AX, FY - KE * 0.05 * k));
        out.push(tx("num", AX - 7, FY - KE * 0.05 * k + 4, t.num(0.05 * k, 2), "end"));
      }
      out.push(tx("num", AX, FY - KE * 0.25 - 14, "(J)", "middle"));
      // the bars, a bar of zero not drawn, with their names under the base line
      [["K", m.K], ["Ug", m.Ug], ["Eth", m.Eth]].forEach(function (b, j) {
        var bx = BX + j * (BW + GAP);
        out.push(bar(b[0], bx, KE * b[1]));
        out.push(tx(b[0] === "K" ? "lab a" : "lab", bx + BW / 2, FY + 15, b[0] === "K" ? it("K") :
          b[0] === "Ug" ? sym("U", "g") : sym("E", "th"), "middle"));
      });
      var xe = BX + 3 * BW + 2 * GAP + 8;
      out.push(ln("line", AX + 6, FY, xe, FY));
      // the head of the group at A, B and C, with no friction
      var u = v.n - Math.floor(v.n + TOL), head = null;
      if (v.f < TOL) {
        if (Math.abs(u) < TOL) head = Math.round(v.n) % 2 === 0 ? "A" : "C";
        else if (Math.abs(u - 0.5) < TOL) head = "B";
      } else if (v.n < TOL) head = "A";
      if (head) out.push(tx("lab", BX + 1.5 * BW + GAP, FY + 32, head, "middle"));
      // the total K + U_g + E_th, dashed, the same at every moment
      var ye = FY - KE * m.tot;
      out.push(ln("ref", AX + 6, ye, xe, ye));
      out.push(tx("lab", xe + 5, ye + 4, it("K") + " + " + sym("U", "g") + " + " + sym("E", "th")));
      return out.join("");
    }
  };
})());
