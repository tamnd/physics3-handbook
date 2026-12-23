/* M2, chapter 11, fig:wsp-doppler-source. The crests of a source at one instant, after it has sent N = 4 crests, one
   each period T. The unit of length is vT, drawn S px long. Left, in grey: a source at rest, circles vT apart. Right,
   live: a source that moves at u = v_src/v to the right. The crest sent n periods ago is a circle of radius n vT round
   the place where the source was then, n u vT behind it. In front the crests are (1 - u) vT apart, behind (1 + u) vT.
   For u >= 1 no crest gets ahead of the source, and the crests lie inside the Mach cone with sin(theta) = 1/u, drawn as two
   lines in ink. At the
   start value u = 0.5 the drawing is that of the still picture, figs/M2/m2-11-doppler-source.py. The front crest
   stays near the right edge, so the source moves to the left as u grows to 1 and then stays at the edge. */
phbFigure("wsp-doppler", (function () {
  var N = 4, S = 13, W = 340, H = 172, Y0 = 76, CX0 = 62, RIGHT = 312;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // v_src, then the text that follows it back on the line
  function vsrc(after) { return it("v") + '<tspan class="sub" dy="3">src</tspan><tspan dy="-3">' + (after || "\u200b") + "</tspan>"; }
  // a spacing on the axis: two short ticks and a line between them
  function gap(c, x1, x2) {
    return ln(c, x1, Y0 - 4, x1, Y0 + 4) + ln(c, x2, Y0 - 4, x2, Y0 + 4) + ln(c, x1, Y0, x2, Y0);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = v.u, m = { back: 1 + u, fb: 1 / (1 + u) };
      if (u < 1e-9) m.say = "rest";
      else if (Math.abs(u - 1) < 1e-9) { m.front = 0; m.mach = 90; m.say = "sonic"; }
      else if (u < 1) { m.front = 1 - u; m.ff = 1 / (1 - u); m.say = "sub"; }
      else { m.mach = Math.asin(1 / u) * 180 / Math.PI; m.say = "cone"; }
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n, u = v.u;
      // left: the source at rest, in grey, with the spacing vT between the third and the fourth crest
      for (n = 1; n <= N; n++) out.push(circ("muted", CX0, Y0, n * S));
      out.push(circ("dot", CX0, Y0, 2.4));
      out.push(gap("tick", CX0 + 3 * S, CX0 + 4 * S));
      out.push(tx("lab", CX0 + 4 * S + 4, Y0 + 4, it("vT"), "start"));
      out.push(tx("lab", CX0, H - 8, t.lang === "vi" ? "nguồn đứng yên" : "source at rest"));
      // right: the moving source; the place of the source n periods ago, and the crest it sent then
      var xs = RIGHT - N * S * Math.max(1 - u, 0);
      for (n = 1; n <= N; n++) {
        var xc = xs - n * u * S;
        out.push(circ("path", xc, Y0, n * S, ' stroke-width="1.3"'));
        if (u > 0) out.push(circ("dot", xc, Y0, 1.3));
      }
      // the Mach cone, tangent to the crests, when the source is as fast as its sound or faster
      if (u > 1 - 1e-9) {
        var th = Math.asin(Math.min(1, 1 / u)), L = N * S * Math.sqrt(Math.max(u * u - 1, 0)) + 22;
        out.push('<polyline class="line" stroke-width="1" points="' + f(xs - L * Math.cos(th)) + "," +
          f(Y0 - L * Math.sin(th)) + " " + f(xs) + "," + f(Y0) + " " + f(xs - L * Math.cos(th)) + "," +
          f(Y0 + L * Math.sin(th)) + '"/>');
      }
      out.push(circ("dot-a", xs, Y0, 3));
      if (u > 0) {
        out.push(ln("force", xs, Y0, xs + 13, Y0));
        out.push('<polygon class="force" points="' + f(xs + 19) + "," + f(Y0) + " " + f(xs + 12) + "," + f(Y0 - 3) +
          " " + f(xs + 12) + "," + f(Y0 + 3) + '"/>');
        // its name above the axis, right of the front crest, where no crest goes
        out.push(tx("lab a", RIGHT + 4, Y0 - 6, vsrc(), "start"));
      }
      // the spacings behind and in front, between the third and the fourth crest; their names under the drawing
      var yb = Y0 + N * S + 17, back = [xs - N * S * (1 + u), xs - 3 * S * (1 + u)];
      out.push(gap("tick", back[0], back[1]));
      var mb = (back[0] + back[1]) / 2;
      out.push(ln("grid", mb, Y0 + 5, mb, yb - 10));
      out.push(tx("lab", mb, yb, "(" + it("v") + " + " + vsrc(")") + it("T")));
      if (u > 0 && u < 0.9) {
        var front = [xs + 3 * S * (1 - u), xs + N * S * (1 - u)], mf = (front[0] + front[1]) / 2;
        var lx = Math.min(mf, W - 34);
        out.push(gap("tick", front[0], front[1]));
        out.push('<polyline class="grid" points="' + f(mf) + "," + f(Y0 + 5) + " " + f(mf) + "," + f(yb - 16) + " " +
          f(lx) + "," + f(yb - 10) + '"/>');
        out.push(tx("lab", lx, yb, "(" + it("v") + " − " + vsrc(")") + it("T")));
      }
      var cap = u < 1e-9 ? (t.lang === "vi" ? "nguồn đứng yên" : "source at rest") :
        (t.lang === "vi" ? "nguồn đi với " : "source moving at ") + t.num(u, 2) + it(" v");
      out.push(tx("lab", 254, H - 8, cap));
      return out.join("");
    },
  };
})());
