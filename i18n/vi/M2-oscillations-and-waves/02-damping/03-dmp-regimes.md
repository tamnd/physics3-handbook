---
title: Tắt dần yếu, tới hạn và mạnh
source: content/M2-oscillations-and-waves/02-damping/03-dmp-regimes.md
source_hash: "ded58a90"
translator: agent
reviewed_by: ""
---

Dây đàn guitar cần ngân, ô tô không nên nảy, còn cánh cửa cần đóng lại mà không sập mạnh. Mỗi vật cần một độ tắt dần riêng. Các nghiệm của @eq:dmp-roots cho ba kiểu chuyển động, và mục này gọi tên từng kiểu rồi tìm xem mỗi kiểu dùng được vào việc gì.

## Ba chế độ

Khi $\gamma < 2\omega_0$, các nghiệm là số phức, và chuyển động là @eq:dmp-underdamped: một dao động bên trong một đường bao co dần. Đây là chế độ **tắt dần yếu**. Một chiếc xích đu, một dây đàn guitar và một [âm thoa]{.idx} đều tắt dần yếu.

Khi $\gamma > 2\omega_0$, cả hai nghiệm đều thực và âm, và chuyển động là tổng của hai hàm mũ giảm,
$$ x(t) = C_+e^{s_+t} + C_-e^{s_-t} , \qquad s_\pm = -\frac{\gamma}{2} \pm \sqrt{\frac{\gamma^2}{4} - \omega_0^2} . $$ {#eq:dmp-overdamped}
Không có dao động. Đây là chế độ **tắt dần mạnh**. Một con lắc trong mật ong trở về từ từ tới điểm thấp nhất rồi dừng. Khi thả không vận tốc đầu từ $x_0$, các điều kiện $C_+ + C_- = x_0$ và $s_+C_+ + s_-C_- = 0$ cho
$$ x(t) = x_0\,\frac{s_-e^{s_+t} - s_+e^{s_-t}}{s_- - s_+} . $$

Khi $\gamma = 2\omega_0$, hai nghiệm bằng nhau, $s_+ = s_- = -\omega_0$. Ranh giới này giữa hai chế độ là **tắt dần tới hạn**. Với $\gamma = b/m$ và $\omega_0 = \sqrt{k/m}$, giá trị tới hạn của hệ số cản là
$$ b_\mathrm{c} = 2\sqrt{km} . $$ {#eq:dmp-critical-b}
Tỉ số $b/b_\mathrm{c} = \gamma/2\omega_0$, gọi là [tỉ số tắt dần]{.idx}, cho biết một dao động tử cách tắt dần tới hạn bao xa. Nó nhỏ hơn 1 khi tắt dần yếu và lớn hơn 1 khi tắt dần mạnh.

Khi hai nghiệm bằng nhau, $e^{s_+t}$ và $e^{s_-t}$ là cùng một hàm, và ta cần một nghiệm thứ hai.

::: derivation der:dmp-critical (Chuyển động khi tắt dần tới hạn)
Cho $\gamma = 2\omega_0$, để @eq:dmp-standard trở thành $\ddot{x} + 2\omega_0\dot{x} + \omega_0^2x = 0$. Một nghiệm là $e^{-\omega_0t}$. Thử $x = Dte^{-\omega_0t}$, với $D$ là một hằng số. Khi đó
$$ \dot{x} = D(1 - \omega_0t)\,e^{-\omega_0t} , \qquad \ddot{x} = D(-2\omega_0 + \omega_0^2t)\,e^{-\omega_0t} , $$
và
$$ \ddot{x} + 2\omega_0\dot{x} + \omega_0^2x = D\left(-2\omega_0 + \omega_0^2t + 2\omega_0 - 2\omega_0^2t + \omega_0^2t\right)e^{-\omega_0t} = 0 . $$
Vậy $te^{-\omega_0t}$ là một nghiệm thứ hai, và mọi chuyển động khi tắt dần tới hạn có dạng
$$ x(t) = (C + Dt)\,e^{-\omega_0t} . $$ {#eq:dmp-critical}
Khi thả không vận tốc đầu từ $x_0$, $C = x_0$ và $D = \omega_0x_0$, nên $x = x_0(1 + \omega_0t)\,e^{-\omega_0t}$.
:::

::: lean der:dmp-critical
Lean kiểm tra rằng $x(t) = (C + Dt)\,e^{-\omega_0t}$ là nghiệm của $\ddot{x} + 2\omega_0\dot{x} + \omega_0^2x = 0$ tại mọi thời điểm, với mọi $C$, $D$ và $\omega_0$ thực. Nó cũng kiểm tra rằng $x = x_0(1 + \omega_0t)\,e^{-\omega_0t}$ có $x(0) = x_0$ và $\dot{x}(0) = 0$. Lean không kiểm tra rằng mọi chuyển động tắt dần tới hạn đều có dạng @eq:dmp-critical.
:::

@fig:dmp-regimes cho thấy ba chế độ từ cùng một trạng thái ban đầu. Khi tắt dần yếu, vật đi qua vị trí cân bằng rồi quay lại. Khi tắt dần mạnh, vật trở về từ từ: tại $\gamma = 5\omega_0$, nó vẫn còn 9 % độ dời ban đầu lúc $t = 12/\omega_0$. Khi tắt dần tới hạn, vật trở về sớm nhất trong ba chế độ, và nó không bao giờ đi qua vị trí cân bằng.

::: figure fig:dmp-regimes {fig=m2-02-regimes width=1 interactive=dmp-regimes}
Chuyển động khi thả không vận tốc đầu từ $x_0$ với tắt dần yếu ($\gamma = 0{,}5\,\omega_0$), tắt dần tới hạn ($\gamma = 2\omega_0$) và tắt dần mạnh ($\gamma = 5\omega_0$), theo $\omega_0t$. Chỉ khi tắt dần yếu, vật mới đi qua vị trí cân bằng.
:::

Vì sao tắt dần mạnh hơn lại làm sự trở về chậm hơn? Khi tắt dần mạnh, tích của hai nghiệm là $s_+s_- = \omega_0^2$, theo @eq:dmp-characteristic, và $s_- \approx -\gamma$ khi $\gamma \gg \omega_0$. Vậy nghiệm chậm là
$$ s_+ \approx -\frac{\omega_0^2}{\gamma} . $$
Hàm mũ nhanh tắt ngay, và vật trở về từ từ với tốc độ $\omega_0^2/\gamma$, càng nhỏ khi tắt dần càng mạnh. Tại $\gamma = 4\omega_0$, nghiệm chậm chính xác là $-0{,}268\,\omega_0$, còn quy tắc cho $-0{,}25\,\omega_0$. Nhìn vào các lực, bạn thấy lí do. Lò xo đẩy khối về bằng lực $-kx$, và bộ giảm chấn chỉ cho nó chuyển động với tốc độ $kx/b$. Bộ giảm chấn càng mạnh thì sự trở về càng chậm.

## Sự trở về nhanh nhất

Sau bao lâu thì khối trở về? Nó không bao giờ về đúng vị trí cân bằng, nên ta hỏi khi nào nó vào một dải nhỏ quanh vị trí đó, chẳng hạn 2 % của $x_0$, và ở lại trong dải. Đây là [thời gian ổn định]{.idx} $t_\mathrm{s}$. @fig:dmp-return-time vẽ nó theo $\gamma$, tính từ các nghiệm chính xác.

::: figure fig:dmp-return-time {fig=m2-02-return-time width=1}
Thời gian ổn định $t_\mathrm{s}$, sau đó chuyển động thả không vận tốc đầu từ $x_0$ ở trong phạm vi 2 % của $x_0$ quanh vị trí cân bằng, theo đơn vị $1/\omega_0$, theo $\gamma/\omega_0$. Tắt dần tới hạn ổn định tại $\omega_0t_\mathrm{s} = 5{,}83$, nhanh nhất trong các chuyển động không đi qua vị trí cân bằng. Tắt dần yếu với $\gamma = 1{,}56\,\omega_0$ đi qua vị trí cân bằng một lần, vọt lố 2 %, và ổn định tại $3{,}6$.
:::

Bên phải tắt dần tới hạn, thời gian tăng gần như tỉ lệ với $\gamma$, đúng như nghiệm chậm cho biết. Bên trái, khối đi qua vị trí cân bằng, và thời gian giảm đột ngột mỗi khi số lần dao động vượt ra ngoài dải bớt đi một. Thời gian nhỏ nhất, $3{,}6/\omega_0$, ở $\gamma \approx 1{,}56\,\omega_0$, thấp hơn tới hạn một chút. Ở đó lần [vọt lố]{.idx} đầu tiên lớn bằng dải. Vậy tắt dần tới hạn là sự trở về nhanh nhất không có vọt lố. Nếu cho phép một lần vọt lố lớn bằng dải, tắt dần ít hơn một chút sẽ nhanh hơn. Bảng cho $\omega_0t_\mathrm{s}$ khi thả không vận tốc đầu với ba độ rộng của dải, tính từ các nghiệm chính xác. Các giá trị tốt nhất nằm ở chỗ lần vọt lố bằng dải.

| Dải | $\gamma/\omega_0$ tốt nhất | $\omega_0t_\mathrm{s}$ tốt nhất | tới hạn | $\gamma = 0{,}5\,\omega_0$ | $\gamma = 4\omega_0$ |
| --- | --- | --- | --- | --- | --- |
| 5 % | 1,38 | 2,86 | 4,74 | 10,8 | 11,5 |
| 2 % | 1,56 | 3,60 | 5,83 | 14,1 | 14,9 |
| 1 % | 1,65 | 4,19 | 6,64 | 17,3 | 17,5 |

@fig:dmp-phase-plane cho thấy cũng những chuyển động đó trong mặt phẳng pha, với $x$ theo phương ngang và $v$ theo phương đứng. Tắt dần yếu là một đường xoắn ốc đi vào gốc tọa độ. Tắt dần mạnh trước hết chạy theo nghiệm nhanh tới đường thẳng $v = s_+x$, rồi đi từ từ dọc theo đường đó về gốc.

::: figure fig:dmp-phase-plane {fig=m2-02-phase-plane width=1}
Mặt phẳng pha, $x/x_0$ theo phương ngang và $v/\omega_0x_0$ theo phương đứng. (a) Tắt dần yếu, $\gamma = 0{,}3\,\omega_0$, từ trạng thái nghỉ tại $x_0$: một đường xoắn ốc đi vào gốc tọa độ. (b) Tắt dần mạnh, $\gamma = 4\omega_0$, từ tám điểm xuất phát trên một đường tròn: mỗi đường đi nhanh tới đường nét đứt $v = s_+x$, với $s_+ = -0{,}268\,\omega_0$, rồi đi từ từ dọc theo nó.
:::

## Bộ đóng cửa và ô tô

Một [bộ đóng cửa tự động]{.idx key="bộ đóng cửa"}, @fig:dmp-door-closer, là một dao động tử tắt dần mà vật nặng là cánh cửa. Một lò xo xoay cánh cửa đóng lại, và một pít-tông đẩy dầu qua một rãnh hẹp. Một van vít điều chỉnh độ rộng của rãnh, và qua đó điều chỉnh độ tắt dần. Khi van mở quá rộng, cánh cửa tắt dần yếu: nó tới khung cửa với tốc độ lớn và sập mạnh. Khi van đóng quá chặt, nó khép lại rất lâu. Khi được chỉnh gần tắt dần tới hạn, nó đóng nhanh nhất có thể mà không sập. Khung cửa chặn cánh cửa ngay tại vị trí cân bằng, nên ở đây ngay cả một lần vọt lố nhỏ cũng là một cú sập, và mục tiêu là sự trở về nhanh nhất không có vọt lố.

::: figure fig:dmp-door-closer {fig=m2-02-door-closer width=1}
(a) Mặt cắt của một bộ đóng cửa. Tay đòn của cánh cửa xoay một bánh răng nhỏ, bánh răng đẩy một pít-tông trong một xi lanh dầu, và một lò xo đẩy pít-tông trở lại. Một van điều chỉnh độ rộng của rãnh mà dầu chảy qua. (b) Góc của cánh cửa theo $\omega_0t$, từ $90^\circ$ ở trạng thái nghỉ, với $\gamma = 0{,}6\,\omega_0$ (cánh cửa sập vào khung), $\gamma = 2\omega_0$ (tới hạn) và $\gamma = 6\omega_0$ (quá mạnh).
:::

Một chiếc ô tô đặt trên bốn lò xo, và một [bộ giảm xóc]{.idx} bên cạnh mỗi lò xo bơm dầu qua các van. @fig:dmp-car-model cho thấy mô hình của một góc xe.

::: figure fig:dmp-car-model {fig=m2-02-car-model width=1}
(a) Một phần tư chiếc ô tô: một phần tư thân xe trên một lò xo và một bộ giảm xóc phía trên một bánh xe. (b) Phép thử nảy: thân xe bị ấn xuống một đoạn $x_0$ rồi được thả ra. Với $b/b_\mathrm{c} = 0{,}3$, như ở ô tô con, nó vọt lố 37 % sau $\qty{0.40}{s}$ và ổn định sau một lần nảy. Với tắt dần tới hạn, nó không vọt lố.
:::

::: example ex:dmp-car-critical (Độ tắt dần của một chiếc ô tô)
Một chiếc ô tô $\qty{1200}{kg}$ đặt trên bốn lò xo cùng tác dụng như $k = \qty{80}{kN/m}$. Hệ số cản $b$ nào ứng với tắt dần tới hạn khi xe nảy? Ô tô con dùng khoảng 0,3 giá trị đó [@slaski2011]. Một chiếc xe như vậy nảy thế nào?

Khi không có tắt dần, $\omega_0 = \sqrt{k/m} = \sqrt{\qty{8.0e4}{N/m}/\qty{1200}{kg}} = \qty{8.16}{rad/s}$, nên $f_0 = \qty{1.30}{Hz}$. Theo @eq:dmp-critical-b,
$$ b_\mathrm{c} = 2\sqrt{km} = 2\sqrt{\qty{8.0e4}{N/m} \times \qty{1200}{kg}} = \qty{1.96e4}{kg/s} . $$
Với 0,3 giá trị này, $b = \qty{5.88e3}{kg/s}$, và với $m = \qty{1200}{kg}$, hệ số tắt dần là $\gamma = b/m = \qty{4.90}{1/s}$. Khi đó $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2/4} = \qty{7.79}{rad/s}$, và $T_\mathrm{d} = \qty{0.807}{s}$. Bị ấn xuống rồi thả ra, thân xe đi qua vị trí nghỉ và vọt lố, tại $t = T_\mathrm{d}/2$, một đoạn bằng
$$ e^{-\gamma T_\mathrm{d}/4} = e^{-0.988} = 0.37 $$
lần độ ấn, như @fig:dmp-car-model cho thấy. Lần vọt lố tiếp theo bằng $0{,}37^2 = 0{,}14$ lần độ ấn, nên chiếc xe ổn định sau khoảng một lần nảy.
:::

Vì sao không dùng tắt dần tới hạn? Một bộ giảm xóc cứng truyền mỗi chỗ xóc của mặt đường lên thân xe, còn một bộ mềm hơn cho xe đi êm hơn. Khảo sát của [Ślaski]{.idx key="Ślaski, Grzegorz"} cho giá trị khoảng 0,3 với ô tô con, gần 1 với xe đua, loại xe cần độ bám đường hơn là sự êm ái, và dưới 0,1 với một bộ giảm xóc đã mòn [@slaski2011]. Một bộ giảm xóc mòn dễ phát hiện bằng [phép thử nảy]{.idx}: chiếc xe chòng chành hai hay ba lần trước khi dừng. Một bộ giảm xóc thật không phải là một bộ giảm chấn bậc nhất đúng nghĩa. Nó cản mạnh hơn khi bị kéo dãn so với khi bị nén, và lực của nó không tỉ lệ với tốc độ [@slaski2011]. Giá trị 0,3 là tỉ số tắt dần hiệu dụng của một mô hình bậc nhất khớp với nó.

Kim của một [đồng hồ đo kim]{.idx key="đồng hồ đo!kim"} gặp cùng bài toán với cánh cửa. Nó cần nhanh chóng chỉ đúng giá trị mà không dao động quanh đó, nên các đồng hồ đo được chế tạo gần tắt dần tới hạn, và @exr:dmp-meter hỏi điều đó có nghĩa là bao nhiêu giây.

::: check chk:dmp-regimes
1. Một vật $\qty{2.0}{kg}$ treo vào một lò xo $\qty{50}{N/m}$. Tìm $b_\mathrm{c}$.
2. Một dao động tử có $\omega_0 = \qty{10}{rad/s}$ và $\gamma = \qty{26}{1/s}$. Tìm hai nghiệm và tốc độ chậm của nó. So sánh với $\omega_0^2/\gamma$.
3. Một bộ đóng cửa làm cánh cửa sập mạnh. Bạn nên mở hay đóng van của nó?
:::
