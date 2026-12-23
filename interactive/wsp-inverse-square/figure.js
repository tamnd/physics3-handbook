/* M2, chapter 11, fig:wsp-energy-spheres. A small source S of the power P = 1 W (the speaker of ex:wsp-speaker) and a
   thin cone from S, cut by a plane through S. The cone cuts a patch from each sphere round S; the patch on the sphere
   of radius r has r^2 times the area A_1 of the patch at r_1 = 1 m (drawn as an arc r times as long, since the patch
   is r times as wide in both directions). The same power crosses every patch, so the intensity is I = P/(4 pi r^2)
   and the amplitude falls as 1/r. The grey arcs are the patches at 1, 2, 3, 4 and 5 m, each named by its area at the
   end of the arc, above the cone; the red arc is the reader's sphere, named under the cone (left of its
   end beyond 3 m), low enough that the edge of the cone passes over the name. The grey circle is the
   whole sphere of 1 m. At the start value r = 2 m the drawing is that of the still picture,
   figs/M2/m2-11-energy-spheres.py: the outer patch has four times the area of the inner one. */
phbFigure("wsp-inverse-square", (function () {
  var P = 1, REFS = [1, 2, 3, 4, 5], W = 340, H = 200, SX = 54, SY = 100, K = 48, CA = 9 * Math.PI / 180;
  var Y_AX = 174;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, after) {
    return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">' + (after || "\u200b") + "</tspan>";
  }
  // the point at the distance r (m) from S, at the angle a above the axis
  function pt(r, a) { return [SX + K * r * Math.cos(a), SY - K * r * Math.sin(a)]; }
  // the arc of the sphere of radius r inside the cone, from the lower edge to the upper one
  function arc(r) {
    var p = [];
    for (var k = 0; k <= 12; k++) p.push(pt(r, -CA + 2 * CA * k / 12).map(f).join(","));
    return p.join(" ");
  }
  function area(a) { return Math.abs(a - Math.round(a)) < 1e-9 ? String(Math.round(a)) : null; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = v.r;
      return { r: r, area: r * r, times: r * r, I: 1000 * P / (4 * Math.PI * r * r), amp: 1 / r,
        say: Math.abs(r - 1) < 1e-9 ? "first" : "law" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], r = v.r, k;
      // the part of the cone between the patch at 1 m and the reader's patch, tinted
      var band = [];
      for (k = 0; k <= 12; k++) band.push(pt(1, -CA + 2 * CA * k / 12));
      for (k = 12; k >= 0; k--) band.push(pt(r, -CA + 2 * CA * k / 12));
      out.push('<polygon class="fill-soft" points="' + band.map(function (p) { return p.map(f).join(","); }).join(" ") +
        '"/>');
      // the whole sphere of 1 m, and the two edges of the cone
      out.push('<circle class="muted" cx="' + f(SX) + '" cy="' + f(SY) + '" r="' + f(K) + '"/>');
      var up = pt(5.35, CA), lo = pt(5.35, -CA);
      out.push(ln("muted", SX, SY, up[0], up[1]), ln("muted", SX, SY, lo[0], lo[1]));
      // the axis of r under the drawing
      out.push(ln("axis", SX, Y_AX, SX + K * 5.35, Y_AX));
      for (k = 0; k <= 5; k++) {
        out.push(ln("tick", SX + K * k, Y_AX, SX + K * k, Y_AX + 4), tx("num", SX + K * k, Y_AX + 15, String(k)));
      }
      out.push(tx("lab", W - 2, Y_AX + 15, it("r") + " (m)", "end"));
      // the grey patches and their names, above the upper edge of the cone; the reader's patch replaces its twin
      REFS.forEach(function (q) {
        if (Math.abs(q - r) < 1e-9) return;
        out.push('<polyline class="muted" stroke-width="1.6" points="' + arc(q) + '"/>');
        var e = pt(q, CA);
        out.push(tx("num", e[0] + 2, e[1] - 6, (q === 1 ? "" : String(q * q)) + it("A") + sub("1"), "start"));
      });
      out.push('<polyline class="path" points="' + arc(r) + '"/>');
      var lo2 = pt(r, -CA), a = area(r * r);
      out.push(tx("lab a", r > 3 ? lo2[0] - 2 : lo2[0] + 2, lo2[1] + 21, it("A") + " = " +
        (a === "1" ? "" : (a || t.num(r * r, 2))) + it("A") + sub("1"), r > 3 ? "end" : "start"));
      // the power flows out along the cone
      out.push(ln("force", SX + 8, SY, SX + 26, SY));
      out.push('<polygon class="force" points="' + f(SX + 32) + "," + f(SY) + " " + f(SX + 25) + "," + f(SY - 3) + " " +
        f(SX + 25) + "," + f(SY + 3) + '"/>');
      out.push('<circle class="dot-a" cx="' + f(SX) + '" cy="' + f(SY) + '" r="3"/>');
      out.push(tx("lab", SX - 6, SY + 15, it("S")));
      out.push(tx("lab", 4, 16, it("P") + " = 1 W", "start"));
      out.push(tx("lab", 4, 32, it("I") + " = " + it("P") + "/(4π" + it("r") + '<tspan class="sup" dy="-4">2</tspan>' +
        '<tspan dy="4">)</tspan>', "start"));
      return out.join("");
    },
  };
})());
