/* S15, chapter 13, fig:flu-scale (02-flu-buoyancy.md, ex:flu-buoyancy, eq:flu-buoyancy), the moving version of the
   still figs/S15/s15-13-scale.py. A body of the volume of the stone, V = 0.50 L (ST_V of _s15_13a.py), hangs on a
   string from a spring scale over a wide beaker of fresh water, rho = 1000 kg/m^3, with g = 9.81 m/s^2. The body is a
   block with straight sides, 7.0 cm tall (a choice for the drawing), so the volume under the water grows in
   proportion to the depth of its bottom while it goes in. The reader sets the depth h of the bottom of the body below
   the surface (from 3.0 cm above it to 12.0 cm below it, clear of the floor of the beaker at 16 cm) and the density
   of the body, rho_body (500 to 8000 kg/m^3, the stone 3000 kg/m^3 at the start). The model:
     F_g = rho_body V g;  V_under = V min(1, max(0, h / 7.0 cm));  F_B = rho V_under g (eq:flu-buoyancy);
     the reading of the scale = F_g - F_B, never below zero.
   A body less dense than water floats at the depth h_f = 7.0 cm x rho_body / rho, where F_B = F_g. Lowered further,
   it stays there, the string goes slack, and the scale reads zero; the drawing then shows the bottom at h_f. A body
   as dense as water reads zero once it is fully under. The rise of the water level in the wide beaker is left out.
   The drawing (550 px for each metre): a stand on the left with an arm that holds the scale, the scale with its
   reading on the right of the case, the string, the body, the beaker, the depth h of the bottom, and an arrow for
   F_B beside the body, its length in proportion to F_B. On the right, the numbers of the model in the order of
   ex:flu-buoyancy. At the start (h = 10.0 cm, 3000 kg/m^3, fully under) it shows the still (b): the scale reads
   9.8 N with F_B = 4.9 N, and the weight read in air is 14.7 N. */
phbFigure("flu-buoyancy", (function () {
  var TOL = 1e-9, G = 9.81, RHO = 1000, V = 0.50e-3, H = 0.07;
  var SW = 560, SH = 312, K = 550, CX = 158, Y0 = 212, YF = Y0 + 0.16 * K, BX0 = 36, BX1 = 280;
  var HP = H * K, WP = 1.2 * H * K, LS = 0.11 * K, CW = 22, CL = 64, STEM = 6, POLE = 16, FBK = 8.8;
  var PX = 300, WATER = "fill:#2f7fc1;fill-opacity:0.16", SURF = "stroke:#2f7fc1;stroke-width:1.3";
  var WORDS = {
    above: ["above the water", "ph\u00eda tr\u00ean m\u1eb7t n\u01b0\u1edbc"],
    going: ["going into the water", "\u0111ang \u0111i v\u00e0o n\u01b0\u1edbc"],
    under: ["fully under the water", "ng\u1eadp ho\u00e0n to\u00e0n trong n\u01b0\u1edbc"],
    zero: ["fully under, it hangs with no help", "ng\u1eadp ho\u00e0n to\u00e0n, v\u1eadt l\u01a1 l\u1eedng"],
    float: ["it floats, and the string is slack", "v\u1eadt n\u1ed5i, v\u00e0 d\u00e2y ch\u00f9ng"],
    water: ["water", "n\u01b0\u1edbc"],
    reading: ["reading = ", "s\u1ed1 ch\u1ec9 = "],
    ofV: [" of ", " c\u1ee7a "],
    noFB: ["no water pushed aside, so ", "v\u1eadt ch\u01b0a chi\u1ebfm ch\u1ed7 n\u01b0\u1edbc, n\u00ean "],
    grows: [" grows as the body goes in", " t\u0103ng khi v\u1eadt \u0111i v\u00e0o n\u01b0\u1edbc"],
    deeper: ["deeper: the reading stays the same", "s\u00e2u h\u01a1n: s\u1ed1 ch\u1ec9 kh\u00f4ng \u0111\u1ed5i"],
    slack: ["the scale reads zero", "l\u1ef1c k\u1ebf ch\u1ec9 s\u1ed1 kh\u00f4ng"]
  };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (extra || "") + ">" + s + "</text>";
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = 7, w = 3.6, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  // the tspans of a label carry the class of their text, so that no part of it is drawn as an outline
  function it(c, s) { return '<tspan class="' + c + ' it">' + s + "</tspan>"; }
  function sp(c, s) { return '<tspan class="' + c + '">' + s + "</tspan>"; }
  function sym(c, s, i) {
    return it(c, s) + '<tspan class="' + c + ' sub" dy="3">' + i + '</tspan><tspan class="' + c + '" dy="-3">\u200b</tspan>';
  }

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var D = v.h / 100, rb = v.rb, mass = rb * V, Fg = mass * G;
      var fl = rb < RHO - TOL && D >= H * rb / RHO - TOL;
      var Db = fl ? H * rb / RHO : D;
      var fr = Math.min(1, Math.max(0, Db / H)), Vu = V * fr, FB = fl ? Fg : RHO * Vu * G;
      var m = { dep: Db * 100, pu: 100 * fr, Vu: Vu * 1000, rb: rb, m: mass, Fg: Fg, FB: FB,
                R: fl ? 0 : Math.max(0, Fg - FB), q: rb / RHO, rf: RHO * Fg / (RHO * V * G) };
      m.say = fl ? "float" : (fr < TOL ? "above" : (fr < 1 - TOL ? "going" : (Math.abs(rb - RHO) < TOL ? "zero" : "under")));
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'];
      var vi = t.lang === "vi" ? 1 : 0, A = "num", big = ' style="font-size:11px"';
      var yb = Y0 + K * m.dep / 100, ytop = yb - HP;               // the bottom and the top of the body
      var hook = Y0 + K * v.h / 100 - HP - LS;                     // the hook of the scale, set by h
      var cb = hook - STEM, ct = cb - CL, arm = ct - 6;
      // the table, the stand and its arm
      out.push(rect("ground", 4, YF, BX1 + 10, 6));
      out.push(rect("ground", POLE - 9, YF - 5, 26, 5));
      out.push(ln("line", POLE, YF - 5, POLE, 4, ' style="stroke-width:3"'));
      out.push(rect("body", POLE - 5, arm - 5, 10, 10, ' style="stroke-width:1"'));
      out.push(ln("line", POLE + 5, arm, CX, arm, ' style="stroke-width:2.2"'));
      out.push(ln("line", CX, arm, CX, ct, ' style="stroke-width:1.2"'));
      // the water and the beaker
      out.push(rect("bg", BX0, Y0, BX1 - BX0, YF - Y0, ' style="' + WATER + '"'));
      out.push(ln("line", BX0, Y0, BX1, Y0, ' style="' + SURF + '"'));
      out.push('<polyline class="line" points="' + f(BX0) + "," + f(Y0 - 22) + " " + f(BX0) + "," + f(YF) + " " +
        f(BX1) + "," + f(YF) + " " + f(BX1) + "," + f(Y0 - 22) + '"/>');
      out.push(tx(A, BX0 + 6, YF - 22, WORDS.water[vi], "start", big));
      out.push(tx(A, BX0 + 6, YF - 8, it(A, "\u03c1") + sp(A, " = " + t.num(RHO, 0) + " kg/m\u00b3"), "start", big));
      // the scale: the case, the spring, the pointer and the hook, with the reading on the right of the case
      out.push(rect("body", CX - CW / 2, ct, CW, CL, ' rx="3" style="stroke-width:1.2"'));
      var zz = [], k, n = 10, y1 = ct + 5, y2 = cb - 16;
      for (k = 0; k <= n; k++) zz.push(f(CX + (k === 0 || k === n ? 0 : (k % 2 ? -5 : 5))) + "," + f(y1 + (y2 - y1) * k / n));
      out.push('<polyline class="line" points="' + zz.join(" ") + '" style="stroke-width:1"/>');
      out.push(ln("line", CX - 6, y2, CX + 6, y2, ' style="stroke-width:1.4"'));
      out.push(ln("line", CX, y2, CX, hook, ' style="stroke-width:1.2"'));
      out.push(tx(A, CX + CW / 2 + 6, (ct + cb) / 2 + 4, t.num(m.R, 1) + " N", "start", big));
      // the string: straight while it holds the body, slack when the body floats
      var slack = Math.max(0, LS - (ytop - hook));
      if (slack < 0.5) {
        out.push(ln("line", CX, hook, CX, ytop, ' style="stroke-width:1"'));
      } else {
        var bu = 0.55 * slack;
        out.push('<path class="line" d="M ' + f(CX) + " " + f(hook) + " C " + f(CX + bu) + " " + f(hook + 4) + ", " +
          f(CX + bu) + " " + f(ytop - 4) + ", " + f(CX) + " " + f(ytop) + '" style="stroke-width:1;fill:none"/>');
      }
      // the body: an opaque block, then the grey of the stone
      out.push(rect("bg", CX - WP / 2, ytop, WP, HP, ' rx="6"'));
      out.push(rect("body", CX - WP / 2, ytop, WP, HP, ' rx="6" style="fill:var(--ink-3, #888);fill-opacity:0.45;stroke-width:1.4"'));
      // the depth h of the bottom below the surface, on the left of the body
      // a label baseline whose box (10 above, 3 below) would sit on the surface line moves just above or below it
      function off(ly) { return ly > Y0 - 3 && ly < Y0 + 10 ? (ly < Y0 + 4 ? Y0 - 4 : Y0 + 13) : ly; }
      var hx = CX - WP / 2 - 12;
      if (Math.abs(yb - Y0) > 9) {
        out.push(arrow("vel", hx, (Y0 + yb) / 2, hx, Y0) + arrow("vel", hx, (Y0 + yb) / 2, hx, yb));
      } else if (Math.abs(yb - Y0) > 0.5) {
        out.push(ln("line", hx, Y0, hx, yb, ' style="stroke-width:1"'));
      }
      out.push(ln("muted", hx - 5, yb, CX - WP / 2 - 2, yb));
      out.push(tx(A, hx - 5, off((Y0 + yb) / 2 + 4 + (Math.abs(yb - Y0) < 16 ? (yb > Y0 ? 12 : -10) : 0)),
        it(A, "h") + sp(A, " = " + t.num(m.dep, 1) + " cm"), "end", big));
      // the buoyant force, beside the body, its length in proportion to F_B
      var fx = CX + WP / 2 + 13, fl = FBK * m.FB;
      if (fl > 3) out.push(arrow("force", fx, yb, fx, yb - fl));
      out.push(tx(A, fx + 7, off(yb - Math.max(fl, 12) / 2 + 4), sym(A, "F", "B") + sp(A, " = " + t.num(m.FB, 1) + " N"), "start", big));
      // the numbers, in the order of ex:flu-buoyancy
      var y = 26, dy = 21, bold = ' style="font-size:12px;font-weight:600"';
      out.push(tx(A, PX, y, WORDS[m.say][vi], "start", bold));
      y += 28;
      out.push(tx(A, PX, y, sym(A, "\u03c1", "body") + sp(A, " = " + t.num(m.rb, 0) + " kg/m\u00b3,  ") + it(A, "V") +
        sp(A, " = " + t.num(V * 1000, 2) + " L"), "start", big));
      y += dy;
      out.push(tx(A, PX, y, it(A, "m") + sp(A, " = ") + sym(A, "\u03c1", "body") + it(A, "V") + sp(A, " = " +
        t.num(m.m, 2) + " kg"), "start", big));
      y += dy;
      out.push(tx(A, PX, y, sym(A, "F", "g") + sp(A, " = ") + it(A, "m") + it(A, "g") + sp(A, " = " + t.num(m.Fg, 1) + " N"),
        "start", big));
      y += dy + 6;
      out.push(tx(A, PX, y, sym(A, "V", "under") + sp(A, " = " + t.num(m.Vu, 2) + " L, " + t.num(m.pu, 0) + " %" +
        WORDS.ofV[vi]) + it(A, "V"), "start", big));
      y += dy;
      out.push(tx(A, PX, y, sym(A, "F", "B") + sp(A, " = ") + it(A, "\u03c1") + sym(A, "V", "under") + it(A, "g") +
        sp(A, " = " + t.num(m.FB, 1) + " N"), "start", big));
      y += dy + 6;
      out.push(tx(A, PX, y, sp(A, WORDS.reading[vi]) + sym(A, "F", "g") + sp(A, " \u2212 ") + sym(A, "F", "B") +
        sp(A, " = " + t.num(m.R, 1) + " N"), "start", big));
      y += dy + 6;
      var FBs = sym(A, "F", "B"), Fgs = sym(A, "F", "g");
      if (m.say === "above") {
        out.push(tx(A, PX, y, sp(A, WORDS.noFB[vi]) + FBs + sp(A, " = 0"), "start", big));
      } else if (m.say === "going") {
        out.push(tx(A, PX, y, FBs + sp(A, WORDS.grows[vi]), "start", big));
      } else if (m.say === "under") {
        out.push(tx(A, PX, y, Fgs + sp(A, "/") + FBs + sp(A, " = " + t.num(m.q, 2) + " = ") + sym(A, "\u03c1", "body") +
          sp(A, "/") + it(A, "\u03c1"), "start", big));
        out.push(tx(A, PX, y + dy, sp(A, WORDS.deeper[vi]), "start", big));
      } else {
        out.push(tx(A, PX, y, FBs + sp(A, " = ") + Fgs + sp(A, ", " + WORDS.slack[vi]), "start", big));
        if (m.say === "zero") out.push(tx(A, PX, y + dy, sp(A, WORDS.deeper[vi]), "start", big));
      }
      return out.join("");
    }
  };
})());
