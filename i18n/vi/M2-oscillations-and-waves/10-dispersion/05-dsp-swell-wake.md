---
title: Sóng lừng và vệt sóng sau tàu
source: content/M2-oscillations-and-waves/10-dispersion/05-dsp-swell-wake.md
source_hash: "993b6c21"
translator: agent:m1ch13
reviewed_by: ""
---

Một [cơn bão]{.idx key="bão!sóng lừng từ"} ở xa ngoài khơi tạo ra cùng lúc sóng của rất nhiều chu kì. Vài ngày sau, những con sóng dài và êm tràn tới một bờ biển nơi trời lặng gió. Đó là [sóng lừng]{.idx}. Người lướt sóng biết rằng đợt sóng lừng đầu tiên từ một cơn bão xa có chu kì dài nhất, và chu kì ngắn dần trong mấy ngày tiếp theo. Một chiếc thuyền trên mặt hồ lặng để lại phía sau một vệt sóng có hình dạng cố định, và vệt sóng sau một con vịt có cùng góc với vệt sóng sau một con tàu. Cả hai điều đó đều đến từ một tính chất của nước sâu: năng lượng của sóng chạy với tốc độ bằng một nửa tốc độ của đỉnh sóng. Mục này dùng hệ thức của nước sâu $\omega^2 = gk$ ở @sec:dsp-water. Mục đó chỉ phát biểu hệ thức chứ không chứng minh; tập M5 (Cơ học chất lưu) sẽ suy ra nó từ chuyển động của nước.

## Vận tốc nhóm của sóng nước sâu {#sec:dsp-swell-speed}

Ở nước sâu $\omega = \sqrt{gk}$, với $g = \const{g}$. Vận tốc pha là $v_\mathrm{p} = \omega/k = g/\omega$. Vận tốc nhóm là đạo hàm, như ở @eq:dsp-gravity-group, ở đây viết theo $\omega$:
$$ v_\mathrm{g} = \frac{\mathrm{d}\omega}{\mathrm{d}k} = \frac{g}{2\sqrt{gk}} = \frac{g}{2\omega} = \frac{v_\mathrm{p}}{2}. $$ {#eq:dsp-deep-group}
Với $\omega = 2\pi/T$, cả hai vận tốc đều tỉ lệ thuận với chu kì $T$:
$$ v_\mathrm{p} = \frac{gT}{2\pi}, \qquad v_\mathrm{g} = \frac{gT}{4\pi}. $$ {#eq:dsp-swell-vg}
Với $T = \qty{10}{s}$, ta có $\omega = \qty{0.628}{rad/s}$, $k = \omega^2/g = \qty{0.0402}{rad/m}$ và $\lambda = 2\pi/k = \qty{156}{m}$. Đỉnh sóng chạy với $v_\mathrm{p} = \qty{15.6}{m/s}$ còn năng lượng chạy với $v_\mathrm{g} = \qty{7.8}{m/s}$. Một quy tắc dễ nhớ: tính bằng mét trên giây, $v_\mathrm{g}$ xấp xỉ $0{,}8$ lần chu kì tính bằng giây. @fig:dsp-swell-speeds vẽ cả hai đường.

::: figure fig:dsp-swell-speeds {fig=m2-10-swell-speeds width=0.9}
Nước sâu. Trái: vận tốc pha $v_\mathrm{p} = gT/(2\pi)$ và vận tốc nhóm $v_\mathrm{g} = gT/(4\pi)$ theo chu kì $T$. Sóng chu kì dài chạy nhanh, và năng lượng luôn chạy với tốc độ bằng một nửa tốc độ của đỉnh sóng. Phải: bước sóng $\lambda = gT^2/(2\pi)$ tăng theo bình phương của chu kì.
:::

Nước được coi là sâu đối với một sóng khi độ sâu lớn hơn khoảng một nửa bước sóng (@sec:dsp-water). Sóng lừng chu kì $\qty{20}{s}$ có $\lambda = \qty{625}{m}$, nên trên đại dương mở, sâu chừng $\qty{4}{km}$, nó vẫn ở trong nước sâu. Chỉ khi tới gần bờ nó mới cảm nhận được đáy.

## Cơn bão xa phân loại sóng của nó {#sec:dsp-swell-sorting}

Một cơn bão thổi chừng một ngày trên một vùng đại dương. Coi nó là một điểm cách phao một khoảng $D$, và là một sự kiện xảy ra tại thời điểm $t_0$. Cơn bão tạo ra sóng của mọi chu kì. Mỗi chu kì đi thành một nhóm với vận tốc nhóm $v_\mathrm{g}$ riêng của nó, nên chu kì $T$ tới phao tại thời điểm
$$ t - t_0 = \frac{D}{v_\mathrm{g}} = \frac{4\pi D}{gT}. $$ {#eq:dsp-swell-arrival}
Chu kì dài tới trước. Cơn bão phát ra một vùng biển động hỗn tạp, và đại dương phân loại nó theo chu kì trên đường đi, giống như lăng kính tách ánh sáng trắng thành các màu. @fig:dsp-swell-sorting vẽ các nhóm sóng thành những đường thẳng trong mặt phẳng khoảng cách và thời gian.

::: figure fig:dsp-swell-sorting {fig=m2-10-swell-sorting width=0.9}
Sóng lừng tính toán từ một cơn bão ở khoảng cách $0$ tại thời điểm $0$. Trái: nhóm sóng của mỗi chu kì chạy với $v_\mathrm{g}$ riêng, nên các đường của chúng trong mặt phẳng khoảng cách $x$ và thời gian $t$ toả ra như nan quạt. Một phao ở $D = \qty{3000}{km}$ nhận chu kì $\qty{20}{s}$ sau $\qty{53.4}{h}$ và chu kì $\qty{14}{s}$ sau $\qty{76.2}{h}$. Phải: tần số tại phao là một đường thẳng theo thời gian, bắt đầu từ thời điểm có bão. Bão càng xa thì độ dốc càng nhỏ.
:::

::: example ex:dsp-swell-arrival (Sóng lừng từ một cơn bão cách 3000 km)
Một cơn bão cách bờ biển $D = \qty{3000}{km}$ tạo ra sóng của mọi chu kì. Khi nào sóng chu kì $\qty{20}{s}$ và sóng chu kì $\qty{14}{s}$ tới bờ? Coi đường đi là nước sâu, và lấy $g = \const{g}$.

*Ước lượng.* Theo quy tắc ở trên, với $\qty{20}{s}$ thì $v_\mathrm{g} \approx \qty{16}{m/s}$, khoảng $\qty{58}{km/h}$. Như vậy mất $3000/58 \approx 52$ giờ, khoảng hai ngày.

*Lời giải.* Theo @eq:dsp-swell-vg,
<!-- phb:allow N002 the period in brackets is the argument of v_g, not a factor -->
$$ v_\mathrm{g}(\qty{20}{s}) = \frac{gT}{4\pi} = \qty{15.61}{m/s}, \qquad v_\mathrm{g}(\qty{14}{s}) = \qty{10.93}{m/s}. $$
Theo @eq:dsp-swell-arrival, thời gian truyền là
$$ t_{20} = \frac{\qty{3.0e6}{m}}{\qty{15.61}{m/s}} = \qty{1.922e5}{s} = \qty{53.4}{h}, \qquad t_{14} = \frac{\qty{3.0e6}{m}}{\qty{10.93}{m/s}} = \qty{2.745e5}{s} = \qty{76.2}{h}. $$

Sóng lừng chu kì $\qty{20}{s}$ tới bờ $\qty{53.4}{h}$ sau cơn bão, còn sóng lừng chu kì $\qty{14}{s}$ tới muộn hơn $\qty{22.9}{h}$, tức sau $\qty{76.2}{h}$.

*Kiểm tra.* Thời gian tỉ lệ với $1/T$: $53{,}4 \times 20/14 = 76{,}3$, khớp trong phạm vi làm tròn. Một bờ biển đón sóng lừng $\qty{20}{s}$ vào sáng thứ Hai có thể chờ sóng lừng $\qty{14}{s}$ vào sáng sớm thứ Ba.
:::

Tại phao, ta dùng tần số $f = 1/T$ thay cho chu kì. Khi đó thời điểm sóng tới là một hàm bậc nhất của $f$, nên $f$ cũng là một hàm bậc nhất của thời gian.

::: derivation der:dsp-swell-ridge (Tần số của sóng lừng tăng theo một đường thẳng)
Thay $T = 1/f$ vào @eq:dsp-swell-arrival: $t - t_0 = 4\pi D f/g$. Giải ra $f$:
$$ f = \frac{g\,(t - t_0)}{4\pi D}. $$ {#eq:dsp-swell-ridge}
Tần số tại phao tăng theo một đường thẳng theo thời gian, với độ dốc $\dot{f} = \mathrm{d}f/\mathrm{d}t = g/(4\pi D)$. Đường thẳng cắt $f = 0$ tại thời điểm $t_0$ của cơn bão. Vậy độ dốc đo được cho ta khoảng cách, $D = g/(4\pi \dot{f})$, còn đường thẳng cho ta thời điểm có bão.
:::

Với $D = \qty{3000}{km}$, độ dốc là $g/(4\pi D) = \qty{2.60e-7}{Hz/s}$, tức $\qty{0.0225}{Hz}$ mỗi ngày. Một cơn bão xa gấp đôi cho độ dốc bằng một nửa. Phao không cần bản đồ thời tiết. Nó chỉ cần một chiếc đồng hồ và một phổ sóng.

Năm 1963, [Munk]{.idx key="Munk, Walter H."}, [Miller]{.idx key="Miller, Gaylord R."}, [Snodgrass]{.idx key="Snodgrass, Frank E."} và [Barber]{.idx key="Barber, Norman F."} đã dùng đúng quy tắc này [@munk1963]. Họ ghi sóng lừng tại [đảo San Clemente]{.idx}, ngoài khơi miền nam California, với độ phân giải tần số đủ tốt để thấy các đường gờ thẳng. Từ độ dốc và từ hướng của sóng, họ lần ra rằng sóng lừng mùa hè ở California đến từ các cơn bão mùa đông ở Nam Bán Cầu. Một số cơn bão nằm ở Ấn Độ Dương, phía bên kia Trái Đất.

## Sóng lừng tại một phao thật {#sec:dsp-swell-buoy}

Phao 46086 của [Trung tâm Dữ liệu Phao Quốc gia Hoa Kỳ]{.idx} (NDBC) nổi trên lòng chảo San Clemente, cách hòn đảo nơi Munk làm việc khoảng $\qty{50}{km}$, ở chỗ nước sâu $\qty{1862}{m}$ [@ndbc2026]. Cứ 30 phút, nó đo [mật độ phổ]{.idx} của sóng, tức năng lượng sóng trên một đơn vị tần số, trong 47 dải tần số. Bộ dữ liệu `data/M2/ndbc-spectra` của cuốn sách này giữ năm ngày phổ sóng như vậy, từ ngày 26 đến ngày 30 tháng 11 năm 2024, cùng với hướng trung bình mà sóng lừng đi tới. @fig:dsp-buoy-spectrogram vẽ các phổ thành một bản đồ thời gian và tần số.

::: figure fig:dsp-buoy-spectrogram {fig=m2-10-buoy-spectrogram width=0.95}
Phổ sóng đo được tại phao 46086, lòng chảo San Clemente, California, từ 00:00 UTC ngày 26 tháng 11 năm 2024 ($t = 0$) đến hết ngày 30 tháng 11 [@ndbc2026]. Mỗi ô là mật độ phổ trung bình trong một giờ ở một dải tần số của phao; ô càng đậm thì năng lượng càng lớn. Một đường gờ sóng lừng xuất hiện gần $\qty{0.05}{Hz}$ vào ngày 27 tháng 11 rồi leo xiên lên tới khoảng $\qty{0.07}{Hz}$. Đường nét đứt là đường khớp của đường gờ, còn các đường chấm chấm cho thấy độ phân tán của phép khớp khi cửa sổ thời gian thay đổi.
:::

Đường gờ là tần số của đỉnh mỗi phổ trong dải sóng lừng, từ $\qty{0.045}{Hz}$ đến $\qty{0.080}{Hz}$. Ở vùng đó các dải của phao rộng $\qty{0.005}{Hz}$, nên ta lấy tần số trung bình của dải đỉnh và hai dải kề nó, có trọng số là mật độ phổ. @fig:dsp-buoy-fit vẽ đường gờ, mỗi nửa giờ một điểm.

::: example ex:dsp-swell-buoy (Khoảng cách tới cơn bão từ số liệu của một phao)
Hãy khớp một đường thẳng với đường gờ trên @fig:dsp-buoy-fit từ $t = \qty{36}{h}$ đến $t = \qty{102}{h}$ (từ 12:00 UTC ngày 27 tháng 11 đến 06:00 UTC ngày 30 tháng 11), rồi tìm khoảng cách $D$ tới cơn bão và thời điểm $t_0$ của cơn bão.

*Ước lượng.* Đường gờ leo từ khoảng $\qty{0.052}{Hz}$ tại $t = \qty{36}{h}$ lên khoảng $\qty{0.070}{Hz}$ tại $t = \qty{102}{h}$: tăng $\qty{0.018}{Hz}$ trong 2,75 ngày, khoảng $\qty{0.0065}{Hz}$ mỗi ngày. Con số đó bằng $0{,}0065/0{,}0225 \approx 0{,}29$ độ dốc ứng với $\qty{3000}{km}$, nên cơn bão ở xa khoảng $3000/0{,}29 \approx 10000$ km.

*Lời giải.* Phép khớp [bình phương tối thiểu]{.idx key="khớp bình phương tối thiểu"} với 132 điểm cho độ dốc $\dot{f} = \qty{7.81e-8}{Hz/s}$: tần số tăng $\qty{0.0067}{Hz}$ mỗi ngày. Theo @eq:dsp-swell-ridge,
$$ D = \frac{g}{4\pi \dot{f}} = \frac{\const{g}}{4\pi \times \qty{7.81e-8}{Hz/s}} = \qty{1.00e7}{m}. $$
Độ tản mát của các điểm quanh đường thẳng cho độ bất định chuẩn chỉ $\qty{200}{km}$. Nhưng các điểm không độc lập với nhau, và kết quả phụ thuộc vào chỗ cửa sổ bắt đầu và kết thúc. Khi cho điểm đầu chạy từ $\qty{30}{h}$ đến $\qty{42}{h}$ và điểm cuối chạy từ $\qty{90}{h}$ đến $\qty{108}{h}$, 20 phép khớp cho $D$ từ $\qty{9200}{km}$ đến $\qty{10600}{km}$. Đường thẳng cắt $f = 0$ tại $t_0 = \qty{-149}{h}$, và 20 phép khớp đặt $t_0$ trong khoảng từ $\qty{-163}{h}$ đến $\qty{-133}{h}$.

Cơn bão cách phao $D = \qty{10000(700)}{km}$, và nó tạo ra sóng lừng vào khoảng ngày 19 tháng 11 năm 2024, sai lệch gần một ngày.

*Kiểm tra.* Với $D = \qty{10000}{km}$, sóng lừng $\qty{20}{s}$ cần $D/v_\mathrm{g} = \qty{1.0e7}{m}/(\qty{15.61}{m/s}) = \qty{178}{h}$, hơn một tuần một chút. Đường khớp đạt $\qty{0.05}{Hz}$ tại $t = \qty{29}{h}$, tức $\qty{178}{h}$ sau $t_0$.
:::

::: figure fig:dsp-buoy-fit {fig=m2-10-buoy-fit width=0.95}
Trái: tần số đường gờ của sóng lừng tại phao 46086, mỗi 30 phút một điểm, với $t = 0$ lúc 00:00 UTC ngày 26 tháng 11 năm 2024. Các điểm đặc nằm trong cửa sổ khớp, giữa hai đường nét đứt, và đường thẳng là đường khớp bình phương tối thiểu, có độ dốc $\dot{f} = \qty{0.0067}{Hz}$ mỗi ngày. Phải: khoảng cách $D = g/(4\pi \dot{f})$ từ các phép khớp trên 20 cửa sổ, theo điểm cuối của cửa sổ. Dải tô màu cho khoảng từ $\qty{9200}{km}$ đến $\qty{10600}{km}$; điểm có màu là phép khớp ở hình bên trái.
:::

Số liệu hướng trong cùng bộ dữ liệu cho thấy sóng lừng tới từ hướng khoảng $186^\circ$, gần như chính nam. Vậy cơn bão ở cách chừng $\qty{10000}{km}$ về phía nam, sâu trong Nam Thái Bình Dương, vào mùa xuân của Nam Bán Cầu. Đó đúng là loại nguồn sóng mà Munk đã tìm ra từ chính bờ biển này. Chúng tôi không đối chiếu với bản đồ thời tiết tháng 11 năm 2024, nên không gọi tên cơn bão hay chỉ ra vị trí chính xác của nó.

Mô hình này có giới hạn. Một cơn bão thật trải rộng hàng trăm kilômét và thổi một ngày hoặc lâu hơn, nên sóng rời đi từ cả một vùng và trong cả một khoảng thời gian, và đường gờ có độ rộng. Gần cuối bản ghi, sóng lừng yếu đi, và sóng do gió tại chỗ bắt đầu che lấp nó. Dù vậy, độ dốc của đường gờ vẫn cho khoảng cách chính xác tới khoảng 7 phần trăm, chỉ từ năm ngày số liệu của một phao vốn chỉ đo chuyển động lên xuống của mặt biển và hướng của nó.

## Vệt sóng Kelvin {#sec:dsp-kelvin}

Một chiếc thuyền chạy với tốc độ không đổi $U$ trên nước sâu. Nhìn từ thuyền, vệt sóng không thay đổi: nó là một hình cố định đi theo thuyền. @fig:dsp-kelvin-wake vẽ hình đó. Đây là [vệt sóng Kelvin]{.idx}, mang tên [William Thomson]{.idx key="Thomson, William"}, tức Lord Kelvin, người đã tìm ra hình dạng của nó năm 1887 [@kelvin1887].

Để một sóng giữ được chỗ của nó trong hình, đỉnh sóng phải theo kịp thuyền. Xét một sóng phẳng có đỉnh chuyển động theo góc $\theta$ so với đường đi của thuyền. Thuyền đi dọc đường đi với tốc độ $U$, và thành phần vận tốc của nó vuông góc với đỉnh sóng là $U\cos\theta$. Vậy đỉnh sóng theo kịp thuyền nếu
$$ v_\mathrm{p} = U\cos\theta. $$ {#eq:dsp-kelvin-pace}
Các sóng ngay sau thuyền, với $\theta = 0$, có $v_\mathrm{p} = U$; theo @eq:dsp-swell-vg bước sóng của chúng là $\lambda = 2\pi U^2/g$. Đó là các sóng ngang, có đỉnh vắt ngang đường đi. Ở $\qty{5}{m/s}$ chúng cách nhau $\qty{16.0}{m}$; ở $\qty{10}{m/s}$, cách nhau $\qty{64.0}{m}$. Các sóng ở góc $\theta$ lớn hơn thì ngắn hơn và chậm hơn.

Năng lượng của mỗi sóng chạy với $v_\mathrm{g} = v_\mathrm{p}/2$, theo @eq:dsp-deep-group. Vì thế sóng chỉ lấp đầy một hình nêm phía sau thuyền, và @fig:dsp-kelvin-construction tìm ra góc của hình nêm đó.

::: derivation der:dsp-kelvin-angle (Nửa góc của vệt sóng Kelvin)
<!-- phb:allow U002 O, B, P and E are points, and OB is a segment -->
Giả sử thuyền ở điểm $O$ tại thời điểm $0$ và ở $B$ tại thời điểm $t$, nên $OB = Ut$. Xét sóng phát ra tại $O$ có đỉnh chuyển động theo góc $\theta$ so với đường đi.

<!-- phb:allow U002 O, B, P and E are points, and OB is a segment -->
*Bước 1: đỉnh sóng ở đâu.* Theo @eq:dsp-kelvin-pace, đỉnh sóng đi được $v_\mathrm{p}t = Ut\cos\theta$ từ $O$, tới điểm $P$ với $OP = OB\cos\theta$. Vậy góc $OPB$ là góc vuông, và $P$ nằm trên đường tròn đường kính $OB$. Đường đỉnh sóng, vuông góc với $OP$, đi qua $B$: đỉnh sóng vẫn gắn với thuyền.

<!-- phb:allow U002 O, B, P and E are points, and OB is a segment -->
*Bước 2: năng lượng ở đâu.* Năng lượng chạy với $v_\mathrm{g} = v_\mathrm{p}/2$, nên nó mới chỉ tới điểm $E$ ở giữa $O$ và $P$, với $OE = \tfrac12 Ut\cos\theta$. Khi $\theta$ thay đổi, $E$ chạy trên đường tròn có đường kính từ $O$ tới trung điểm của $OB$: một đường tròn bán kính $Ut/4$ có tâm ở sau $B$ một khoảng $3Ut/4$.

*Bước 3: mép của vệt sóng.* Sóng phát ra tại mọi điểm trước đó cũng xử sự như vậy, với mọi đường tròn tỉ lệ với khoảng cách tính ngược từ $B$. Vậy năng lượng lấp đầy hình nón đỉnh $B$ tiếp xúc với tất cả các đường tròn nhỏ. [Nửa góc]{.idx key="vệt sóng Kelvin!nửa góc"} $\theta_\mathrm{K}$ của nó thoả mãn
$$ \sin\theta_\mathrm{K} = \frac{Ut/4}{3Ut/4} = \frac{1}{3}, \qquad \theta_\mathrm{K} = \arcsin\frac{1}{3} = 19.47^\circ. $$ {#eq:dsp-kelvin-angle}
:::

::: lean der:dsp-kelvin-angle
<!-- phb:allow U002 O, B, P and E are points, and OB is a segment -->
Lean kiểm tra kết quả của các Bước 2 và 3 trong toạ độ. Nó đặt $B$ ở gốc và $O$ ở $(-D, 0)$, với $D = Ut > 0$, và năng lượng của sóng $\theta$ ở điểm $E = O + \tfrac12 D\cos\theta\,(\cos\theta, \sin\theta)$ của Bước 2. Với mọi $\theta$, nó chỉ ra $3\lvert E_y\rvert \le \lvert BE\rvert$, nên đường từ $B$ tới $E$ hợp với đường đi một góc không quá $\arcsin(1/3)$. Nó cũng chỉ ra rằng có một $\theta$ cho dấu bằng. Bước 1 và $v_\mathrm{g} = v_\mathrm{p}/2$ là giả thiết trong Lean: chúng cho điểm $E$.
:::

::: figure fig:dsp-kelvin-construction {fig=m2-10-kelvin-construction width=0.8}
Cách dựng góc Kelvin. Thuyền đã đi từ $O$ tới $B$. Một sóng phát ra tại $O$ theo góc $\theta$ có đỉnh tại $P$, trên đường tròn nét đứt đường kính $OB$, và đường đỉnh sóng đi qua $B$. Năng lượng của nó mới chỉ ở $E$, giữa đường tới $P$. Với mọi $\theta$, các điểm $E$ nằm trên đường tròn nhỏ, và hai đường thẳng từ $B$ tiếp xúc với đường tròn đó là hai mép của vệt sóng.
:::

Cần ghi nhớ: $19{,}47^\circ$ là *nửa góc*, giữa đường đi và một mép. Góc toàn phần của vệt sóng, từ mép này sang mép kia, là $2\theta_\mathrm{K} = 38{,}9^\circ$, khoảng $39^\circ$. Tốc độ $U$ bị triệt tiêu trong @eq:dsp-kelvin-angle. Trên nước sâu, một con vịt, một chiếc xuồng và một con tàu đều tạo ra vệt sóng có cùng một góc. Thuyền nhanh hơn tạo ra một bản phóng to của cùng hình sóng, lớn theo $U^2$, với cùng góc đó, như @fig:dsp-kelvin-wake cho thấy. Góc này chỉ đến từ thừa số $\tfrac12$ trong $v_\mathrm{g} = v_\mathrm{p}/2$, dấu hiệu đặc trưng của tán sắc ở nước sâu.

::: figure fig:dsp-kelvin-wake {fig=m2-10-kelvin-wake width=0.95 interactive=dsp-wake}
Các đỉnh sóng của vệt sóng Kelvin trên nước sâu, tính bằng phương pháp pha dừng và vẽ cùng một tỉ lệ. Trái: thuyền chạy $\qty{5}{m/s}$; các đỉnh sóng ngang đường đi cách nhau $\qty{16}{m}$. Phải: ở $\qty{10}{m/s}$ chúng cách nhau $\qty{64}{m}$, và cả hình sóng lớn gấp bốn lần. Nửa góc là $19{,}47^\circ$ trong cả hai hình, tức góc toàn phần khoảng $39^\circ$.
:::

Có hai trường hợp quy tắc này không còn đúng. Ở nước nông, hệ thức của @sec:dsp-water ít tán sắc hơn, và góc thay đổi khi $U$ tiến gần $\sqrt{gh}$. Với thuyền nhanh, [Rabaud]{.idx key="Rabaud, Marc"} và [Moisy]{.idx key="Moisy, Frédéric"} đã đo các vệt sóng trên ảnh chụp từ trên không [@rabaud2013]. Khi $U$ lớn hơn khoảng một nửa $\sqrt{gL}$, với $L$ là chiều dài thân thuyền, các đỉnh sóng sáng nhất nằm trong một hình nêm hẹp hơn hình nêm Kelvin, với góc giảm gần đúng theo $1/U$. Thân thuyền dài $L$ chỉ tạo ra yếu ớt những sóng dài hơn $L$ rất nhiều, mà ở tốc độ cao chính những sóng dài này lại tạo nên mép của hình nêm Kelvin.

::: check chk:dsp-swell-wake
1. Một cơn bão ở xa tạo ra sóng chu kì $\qty{12}{s}$ và $\qty{18}{s}$. Sóng nào tới bờ trước, và vì sao?
2. Tại phao X, tần số của sóng lừng tăng $\qty{0.01}{Hz}$ mỗi ngày. Tại phao Y, nó tăng $\qty{0.02}{Hz}$ mỗi ngày. Phao nào gần cơn bão của nó hơn, và gần hơn bao nhiêu lần?
3. Một chiếc thuyền trên nước sâu tăng gấp đôi tốc độ. Góc của vệt sóng và khoảng cách giữa các đỉnh sóng ngang đường đi thay đổi thế nào?
4. Vì sao $19{,}47^\circ$ không phải là góc toàn phần của vệt sóng Kelvin?
:::
