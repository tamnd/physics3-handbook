---
title: Những quan niệm sai
source: content/Q1-modern-physics/02-light-and-fast-particles/07-fst-misconceptions.md
source_hash: "95f38f06"
translator: agent
reviewed_by: ""
---

Sáu ý tưởng sai về hạt nhanh và ánh sáng rất phổ biến, trong sách cũng như trên lớp. Mỗi ý tưởng dưới đây đi kèm bằng chứng bác bỏ nó.

::: misconception mis:fst-mass-grows (Khối lượng của một vật tăng theo tốc độ của nó)
Các sách cũ viết động lượng là $\gamma m$ nhân $v$ và gọi $\gamma m$ là "khối lượng tương đối tính", một khối lượng tăng theo tốc độ. Ta chỉ dùng khối lượng $m$, như nhau ở mọi tốc độ và trong mọi hệ quy chiếu. Ta đặt sự tăng vào đúng chỗ của nó, trong động lượng $\gamma mv$ và năng lượng $\gamma mc^2$ [@okun1989]. Đại lượng $\gamma m$ không đóng vai trò khối lượng trong định luật thứ hai của Newton. Lực dọc theo chuyển động cho gia tốc $F/(\gamma^3 m)$. Lực vuông góc với chuyển động cho $F/(\gamma m)$. Vì vậy không có "khối lượng chuyển động" duy nhất nào dùng được trong $F = ma$. Bài thực hành ở @sec:fst-bertozzi-lab cho thấy cùng điều đó từ dữ liệu. Quy tắc $K = \frac{1}{2}mv^2$ của Newton cho mỗi lần chạy một khối lượng khác nhau, từ $\qty{1.33}{MeV}/c^2$ đến $\qty{29.96}{MeV}/c^2$. Còn một năng lượng nghỉ duy nhất, $\qty{0.589(44)}{MeV}$, khớp với mọi lần chạy theo $K = (\gamma - 1)mc^2$.
:::

::: misconception mis:fst-force-past-c (Một lực tác dụng đủ lâu sẽ đẩy một vật vượt quá $c$)
Lực không đổi làm động lượng thay đổi với tốc độ $F$, nên sau thời gian $t$ vật bắt đầu từ trạng thái nghỉ có $p = Ft$. Tốc độ của vật suy ra từ @eq:fst-velocity, $v/c = pc/E$. Ở đây $E = \sqrt{(pc)^2 + (mc^2)^2}$ luôn lớn hơn $pc$, nên $v < c$ với mọi $t$, đúng như giới hạn tốc độ (@sec:fst-speed-limit). Trong @fig:fst-misc-force, một electron chuyển động trong điện trường $\qty{1}{MV/m}$. Tốc độ $v = Ft/m$ của Newton đạt $c$ sau $\qty{1.70}{ns}$. Sau $\qty{1}{\micro s}$, động lượng là $pc = \qty{299.8}{MeV}$; Newton cho $587c$, còn thuyết tương đối cho $1 - v/c = 1{,}45 \times 10^{-6}$. Lực vẫn thực hiện công, và năng lượng tăng không giới hạn, nhưng tốc độ thì không.
:::

::: figure fig:fst-misc-force {fig=q1-02-misc-force width=0.8}
Một electron bắt đầu từ trạng thái nghỉ trong một điện trường đều $\qty{1}{MV/m}$, lực $\qty{1.60e-13}{N}$. Tốc độ $Ft/m$ của Newton (nét đứt) vượt $c$ ở $\qty{1.70}{ns}$. Tốc độ theo thuyết tương đối, từ $p = Ft$ và $v/c = pc/E$ (nét liền), luôn dưới $c$: nó bằng $0{,}986c$ ở $\qty{10}{ns}$.
:::

::: misconception mis:fst-light-no-momentum (Ánh sáng không có động lượng, vì nó không có khối lượng)
Nói chung động lượng không phải là "khối lượng nhân vận tốc"; $p = mv$ chỉ là dạng của nó cho vật chậm. Hệ thức giữa năng lượng và động lượng, @eq:fst-energy-momentum, cho $p = E/c$ khi $m = 0$, và lí thuyết Maxwell cho cùng kết quả đó với một xung ánh sáng (@eq:fst-light-momentum). Lực đẩy này đã được đo (@sec:fst-momentum-of-light). Nichols và Hull đo áp suất ánh sáng bằng cân xoắn năm 1903. Giá trị họ đo phù hợp với giá trị của Maxwell trong phạm vi sai số [@nichols1903]. Ánh sáng Mặt Trời đẩy mặt đen $\qty{1}{m^2}$ ở khoảng cách của Trái Đất với lực $\qty{4.54}{\micro N}$. Cánh buồm Mặt Trời IKAROS đã dùng lực đẩy này để đổi đường đi trên hành trình tới Sao Kim [@tsuda2011].
:::

::: misconception mis:fst-emc2-moving ($E = mc^2$ là năng lượng của một vật đang chuyển động)
$mc^2$ là năng lượng nghỉ, tức năng lượng của vật đứng yên. Vật chuyển động có năng lượng $E = \gamma mc^2$ (@eq:fst-energy), lớn hơn thế (@sec:fst-momentum-energy). Với các electron $\qty{15}{MeV}$ của Bertozzi, năng lượng nghỉ là $\qty{0.511}{MeV}$, còn năng lượng là $E = \qty{15.511}{MeV}$, lớn hơn 30,4 lần. Hệ thức đầy đủ cho vật tự do là $E^2 = (pc)^2 + (mc^2)^2$; nó chỉ trở thành $E = mc^2$ khi $p = 0$. Với ánh sáng, $m = 0$ và $E = pc$.
:::

::: misconception mis:fst-only-near-c (Thuyết tương đối chỉ quan trọng khi gần tốc độ ánh sáng)
Sai số của $\frac{1}{2}mv^2$ vào khoảng $\frac{3}{4}\beta^2$ ở tốc độ thấp, và nó tăng dần đều, @fig:fst-misc-error. Nó đạt 1 phần trăm ở $v = 0{,}115c$, khi electron có $\qty{3.4}{keV}$ (@sec:fst-units). Các electron trong đèn hình tivi cũ ở $\qty{25}{kV}$ chuyển động với tốc độ $0{,}302c$. Newton cho $0{,}313c$, nhanh quá 3,6 phần trăm. Ở tốc độ thật, động năng thật lớn hơn $\frac{1}{2}mv^2$ 7,4 phần trăm. Kính hiển vi điện tử ở $\qty{300}{kV}$ cần động lượng tương đối tính để tính bước sóng của electron (Chương 11). Thuyết tương đối có quan trọng hay không là tuỳ vào độ chính xác bạn cần, và với electron thì từ vài kilôvôn đã cần đến nó.
:::

::: figure fig:fst-misc-error {fig=q1-02-misc-error width=0.8}
Động năng thật $(\gamma - 1)mc^2$ lớn hơn $\frac{1}{2}mv^2$ ở cùng tốc độ bao nhiêu, theo $v/c$ trên các trục lôgarit. Ở tốc độ thấp phần dư là $\frac{3}{4}\beta^2$, một đường thẳng có hệ số góc 2. Nó bằng 1 phần trăm ở $0{,}115c$ (đường nét đứt). Các dấu: Trái Đất trên quỹ đạo của nó, $\qty{29.8}{km/s}$; electron của hiđrô trong mẫu Bohr của Chương 8, $\alpha c$; các electron của một đèn hình ở $\qty{25}{kV}$; các electron $\qty{0.5}{MeV}$ của Bertozzi.
:::

::: misconception mis:fst-slow-photon (Một photon năng lượng thấp chuyển động chậm hơn ánh sáng)
Với hạt không có khối lượng, $v/c = pc/E = 1$ ở mọi năng lượng (@eq:fst-massless, @sec:fst-energy-momentum). Sóng vô tuyến, ánh sáng nhìn thấy và tia gamma đều chuyển động với tốc độ $c$ trong chân không. Phép thử chặt chẽ nhất đến từ bầu trời. Năm 2009, kính thiên văn tia gamma Fermi thấy một chớp tia gamma ngắn, GRB 090510, mà ánh sáng đã đi khoảng 7 tỉ năm. Một photon $\qty{31}{GeV}$ đến sau lúc chớp bắt đầu $\qty{0.83}{s}$, cùng với các photon có năng lượng nhỏ hơn một triệu lần [@abdo2009]. Giả sử photon này không rời nguồn sớm hơn lúc chớp bắt đầu. Khi đó tốc độ của nó khác tốc độ của các photon năng lượng thấp ít hơn khoảng 4 phần $10^{18}$. Thứ làm ánh sáng chậm lại là vật chất. Trong thuỷ tinh hay trong nước, tốc độ phụ thuộc vào màu, và đó là sự tán sắc, không phải tính chất của photon trong chân không.
:::
