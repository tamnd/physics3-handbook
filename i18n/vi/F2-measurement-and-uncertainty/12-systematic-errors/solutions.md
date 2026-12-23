---
title: Lời giải
source: content/F2-measurement-and-uncertainty/12-systematic-errors/solutions.md
source_hash: "b5eb084c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sys-ready
1. $s/\sqrt{10} = 1{,}5/\sqrt{10}\ \mathrm{mm} = \qty{0.474}{mm}$.
2. Điểm giữa, 0,3 ms, với $u = 0{,}6/\sqrt{12}\ \mathrm{ms} = \qty{0.173}{ms}$.
3. $\zeta = 0{,}12/\sqrt{0{,}03^2 + 0{,}04^2} = 0{,}12/0{,}05 = 2{,}4$. Giá trị này vượt giới hạn 2 trong @eq:cmb-compatible, nên chúng không qua phép thử, và bạn nên tìm một nguyên nhân.
4. Có $5 - 1 = 4$ bậc tự do, nên $R_\mathrm{B} = \sqrt{20/4} = 2{,}24$.
:::

::: answer chk:sys-what
1. Cả hai đều tiến tới $\mu + \qty{2.0}{g}$, vì độ lệch có mặt trong mọi số đọc. Trung bình của 4 số đọc tản $0{,}5/\sqrt{4}\ \mathrm{g} = \qty{0.25}{g}$, và trung bình của 400 số đọc tản $0{,}5/\sqrt{400}\ \mathrm{g} = \qty{0.025}{g}$.
2. Hệ số giãn nở, 0,427 mm so với 0,327 mm của nhiệt độ. Giảm $u(\alpha)$ đi một nửa thì phần đó còn một nửa, 0,213 mm, và cho $u(c) = \qty{0.391}{mm}$.
3. Độ dịch như nhau trong mọi số đọc, nên nó dời tất cả các chấm cùng nhau. Độ tản của các chấm chỉ phụ thuộc vào hiệu giữa các số đọc, và độ dịch triệt tiêu trong mỗi hiệu.
:::

::: answer chk:sys-finding
1. Bằng $\theta_0^2/8$, với $\theta_0 = \qty{0.3491}{rad}$: 1,52 phần trăm. Chu kì chính xác cho 1,516 phần trăm.
2. Sai số hiệu chuẩn của cân nhân mọi số đọc với cùng một thừa số $1 + \epsilon$. Khối lượng riêng là tỉ số $m\rho_\mathrm{w}/m_\mathrm{w}$, nên thừa số xuất hiện ở cả tử và mẫu và triệt tiêu.
3. Cả hai có thể chung một sai số, chẳng hạn cùng một thước dây cho cả hai chiều dài, cùng một hằng số trong cả hai mô hình, hoặc cùng biên độ của một con lắc mà không phương pháp nào hiệu chính.
:::

::: answer chk:sys-michelson
1. Theo @eq:sys-michelson, $\varphi$ tỉ lệ nghịch với $V$, nên nó đổi $150/299\,852 = 5{,}0 \times 10^{-4}$ giá trị của nó. Với góc nhỏ, độ lệch của ảnh đổi cùng tỉ lệ đó, $114 \times 5{,}0 \times 10^{-4}$ mm $= \qty{0.057}{mm}$.
2. Các giá trị của một ngày chung một sai số thay đổi từ ngày này sang ngày khác. Vì vậy các trung bình ngày tản nhiều hơn mức $s/\sqrt{n}$ của các giá trị trong một ngày, và 100 giá trị mang ít thông tin hơn 100 số đọc độc lập.
3. Rằng các sai số được liệt kê là tất cả các sai số, và rằng 100 giá trị là độc lập, để trung bình của chúng có sai số xác suất nhỏ. Hiệu ứng từ ngày này sang ngày khác và hai sai số tìm ra năm 1891 phá vỡ cả hai giả thiết.
:::

::: answer chk:sys-history
1. $z = (6{,}674\,30 - 6{,}674\,08)/0{,}000\,31 = 0{,}71$. Độ dịch nằm gọn trong độ bất định cũ.
2. Bốn độ dịch đến từ một nguyên nhân được đếm thành bốn mục nhưng chỉ là một bằng chứng. Vì vậy 60 giá trị chứa ít hơn 60 phép thử độc lập, và các số đếm 33, 9 và 5 kém chắc chắn hơn vẻ ngoài của biểu đồ tần suất.
3. Tự nó thì chưa. Trong các hằng số của Bailey, 14 phần trăm số cặp chênh nhau hơn 3 và 7,8 phần trăm chênh hơn 5, nên một khoảng cách 4 xảy ra khoảng một lần trong mười. Đó là lí do để tìm một sai số, chứ không phải để loại bỏ kết quả.
:::

## Sai số hệ thống và cách tìm chúng

::: answer exr:sys-predict-check
(a) Không. (b) Không: kết quả của ông nằm trên $c$ 151,5 km/s. (c) Không: 33 trong 60 dịch chuyển vượt quá 1, trong khi một phân bố chuẩn dự đoán 19,0.
:::

::: solution exr:sys-predict-check
(a) Không. Trung bình của $n$ số đọc tiến tới $\mu + b$, và chỉ độ tản giảm theo $1/\sqrt{n}$ (@sec:sys-what). (b) Không. Giá trị 299 944 km/s của ông nằm trên $c$ 151,5 km/s, gấp ba giới hạn 51 km/s của ông (@sec:sys-michelson). (c) Không. Trong 60 độ dịch, 33 độ dịch vượt quá một độ bất định cũ trong khi luật chuẩn dự đoán 19,0, và 5 độ dịch vượt quá ba, trong khi luật chuẩn dự đoán 0,16 (@sec:sys-history).
:::

::: answer exr:sys-mse
(b) 1,530 mm, 0,561 mm, 0,335 mm và 0,304 mm. (c) Tại $n = 25$.
:::

::: solution exr:sys-mse
(a) Từ @eq:sys-model, $\bar{x} = \mu + b + \bar{e}$, nên $\bar{x} - \mu = b + \bar{e}$. Bình phương rồi lấy trung bình: $\langle (b + \bar{e})^2 \rangle = b^2 + 2b\langle \bar{e} \rangle + \langle \bar{e}^2 \rangle = b^2 + \sigma^2/n$. (b) $\sqrt{0{,}30^2 + 1{,}5^2/n}$ mm cho 1,530 mm, 0,561 mm, 0,335 mm và 0,304 mm. (c) Tại $n = (\sigma/b)^2 = 25$, nơi cả hai số hạng đều bằng 0,09 mm². Vượt quá đó, sai số của trung bình chỉ có thể giảm từ 0,424 mm xuống 0,30 mm, dù bạn lấy bao nhiêu số đọc.
:::

::: answer exr:sys-cold-tape
(a) $c = \qty{-1.401}{mm}$ và $L = \qty{15.22860}{m}$. (b) $u(c) = \qty{0.213}{mm}$.
:::

::: solution exr:sys-cold-tape
(a) $\Delta t = -8{,}0$ °C, nên $c = \bar{x}\,\alpha\,\Delta t = 15{,}2300 \times 11{,}5 \times 10^{-6} \times (-8{,}0)\ \mathrm{m} = \qty{-1.401}{mm}$. Thước lạnh ngắn lại và đọc dài ra, và $L = \qty{15.22860}{m}$. (b) Nhiệt độ cho $\bar{x}\,\alpha\,u(t) = \qty{0.175}{mm}$ và hệ số cho $\bar{x}\,u(\alpha)\,\lvert \Delta t \rvert = \qty{0.122}{mm}$, nên $u(c) = \qty{0.213}{mm}$. (c) Phần do $u(\alpha)$ tăng theo $\lvert \Delta t \rvert$ và theo chiều dài, và cả hai đều nhỏ hơn ở đây: 8,0 °C so với 15,0 °C, và 15,23 m so với 28,45 m.
:::

::: answer exr:sys-amplitude-15
(a) 1,0085857. (b) Thấp 0,855 phần trăm. (c) $u = 0{,}0023$, tức 0,23 phần trăm.
:::

::: solution exr:sys-amplitude-15
(a) $\theta_0 = \qty{0.2618}{rad}$ và $\theta_0^2/16 = 0{,}0042837$, nên thừa số là 1,0085857. (b) Thấp 0,855 phần trăm, theo chu kì chính xác. Gần đúng bậc nhất $\theta_0^2/8$ cho 0,857 phần trăm. (c) Đạo hàm của thừa số là $2(1 + \theta_0^2/16)\,\theta_0/8 = 0{,}06573$ trên mỗi radian. Với $u(\theta_0) = \qty{0.03491}{rad}$, thừa số có $u = 0{,}0023$, tức 0,23 phần trăm. Con số đó nhỏ hơn một phần ba sai số 0,86 phần trăm mà hiệu chính loại bỏ.
:::

::: answer exr:sys-coin-stacks
(a) Không. (b) Phương pháp: cân các đồng xu trong nước. (c) Một đồng xu chứa cùng tỉ lệ không khí như cả chồng.
:::

::: solution exr:sys-coin-stacks
(a) Không. Mỗi đồng xu thêm vào cùng một lượng không khí, nên tỉ lệ không khí, và khối lượng riêng, giữ nguyên với mọi chồng. (b) Đổi phương pháp thay vì đổi số lượng: cân các đồng xu trong nước, như trong @ex:sys-coin. Số đồng xu là một điều kiện mà sai số này không phụ thuộc vào. (c) Thước kẹp ở vành đọc phần dày nhất của đồng xu, và hình nổi cùng các chỗ lõm của mặt xu nằm bên trong bề dày đó. Vì vậy một đồng xu chứa cùng tỉ lệ không khí như cả chồng.
:::

::: answer exr:sys-drift
(a) $\qty{0.0030}{g}$. (b) Có: hệ số góc bằng 13 lần độ bất định chuẩn của nó. (c) Số đọc ở khoảng giữa đợt đo; độ tản phần dư 0,0081 g. (d) Để cân ấm lên trước, hoặc cân lần lượt quả cân và một quả cân đã biết.
:::

::: solution exr:sys-drift
(a) $s/\sqrt{40} = \qty{0.0030}{g}$. (b) Có. Hệ số góc bằng 13 lần độ bất định chuẩn của nó. (c) Trung bình ước lượng số đọc ở khoảng giữa đợt đo, vào khoảng phút thứ 20, chứ không phải một tính chất của quả cân. Độ tản phần dư 0,0081 g mô tả cân khi ổn định. Giá trị ở (a) không phải là một độ bất định hợp lệ, vì các số đọc không tản quanh một giá trị. (d) Để cân ấm lên cho đến khi số đọc ngừng leo, hoặc đặt cân về không trước mỗi lần đọc. Tốt hơn nữa, cân lần lượt quả cân và một quả cân đã biết, để sự trôi là chung cho cả hai.
:::

## Michelson và lịch sử của các hằng số

::: answer exr:sys-michelson-temp
(a) 2,7 độ bất định chuẩn, và 77 km/s trên cả đợt đo. (b) Trong từng ngày, hệ số góc phù hợp với số không, nhưng dữ liệu không loại trừ được hiệu ứng. (c) Chẳng hạn bán kính, cách chỉnh các gương hoặc giờ đọc số. (d) Thay đổi nhiệt độ trong cùng một ngày, theo một thứ tự ngẫu nhiên.
:::

::: solution exr:sys-michelson-temp
(a) $2{,}42/0{,}89 = 2{,}7$ độ bất định chuẩn, và $2{,}42 \times 32$ km/s $= \qty{77}{km/s}$ trên cả đợt đo. (b) Trong từng ngày, hệ số góc là $0{,}34 \pm 1{,}08$ km/s mỗi °F, phù hợp với số không. Hiệu ứng nằm ở sự khác nhau giữa các ngày. Nhưng hệ số góc trong ngày cũng chỉ thấp hơn 2,42 một khoảng bằng 1,9 độ bất định của nó, nên dữ liệu cũng không loại trừ được hiệu ứng. (c) Bất cứ điều gì thay đổi theo ngày: bán kính, cách chỉnh các gương, giờ đọc số hoặc mắt của người quan sát. Bán kính chỉ đổi trong những ngày sau. (d) Chủ động thay đổi nhiệt độ trong cùng một ngày, theo một thứ tự ngẫu nhiên. Hãy làm nóng dụng cụ, hoặc đọc vào buổi sáng mát và buổi trưa nóng.
:::

::: answer exr:sys-alpha-term
(b) $\delta\alpha/\alpha = +4{,}66 \times 10^{-9}$. (c) Số hạng này dự đoán $-4{,}66 \times 10^{-9}$; phần $0{,}25 \times 10^{-9}$ còn lại đến từ các lí thuyết và dữ liệu mới khác.
:::

::: solution exr:sys-alpha-term
(a) Giữ $a_\mathrm{e}$ cố định: $0 = \delta a_\mathrm{e} = \delta\alpha/(2\pi) + \delta A\,(\alpha/\pi)^4$. Vậy $\delta\alpha = -2\pi\,\delta A\,(\alpha/\pi)^4$, và chia cho $\alpha$ thì được $\delta\alpha/\alpha = -2\,\delta A\,(\alpha/\pi)^3$. (b) $\delta A = -0{,}1861$ và $(\alpha/\pi)^3 = 1{,}253 \times 10^{-8}$, nên $\delta\alpha/\alpha = +4{,}66 \times 10^{-9}$. Khi đó $\alpha^{-1}$ giảm $4{,}66 \times 10^{-9}$ giá trị của nó, gấp 6,8 lần độ bất định tương đối của năm 2006, $6{,}86 \times 10^{-10}$. (c) Số hạng này dự đoán $-4{,}66 \times 10^{-9}$, so với $-4{,}41 \times 10^{-9}$ quan sát được. Phần còn lại, $0{,}25 \times 10^{-9}$, đến từ các lí thuyết và dữ liệu mới khác của năm 2010.
:::

::: hint exr:sys-alpha-term
Lấy đạo hàm của $a_\mathrm{e}$ theo $\alpha$ và theo hệ số. Trong đạo hàm thứ nhất chỉ giữ $\tfrac12(\alpha/\pi)$, và đặt tổng của hai thay đổi bằng không.
:::

::: answer exr:sys-viscosity
(a) $1831{,}4 \times 10^{-7}$, cao hơn giá trị của Millikan 0,41 phần trăm. (b) $4{,}798 \times 10^{-10}$ esu, 81 phần trăm của khoảng cách. (c) 0,49 phần trăm ở $e$.
:::

::: solution exr:sys-viscosity
(a) $\eta = 1824 \times (4{,}803\,20/4{,}774)^{2/3} \times 10^{-7} = 1831{,}4 \times 10^{-7}$, chỉ cao hơn giá trị của Millikan 0,41 phần trăm. (b) $e = 4{,}774 \times (1830{,}0/1824)^{3/2} \times 10^{-10}$ esu $= 4{,}798 \times 10^{-10}$ esu. Nó lấp được 81 phần trăm khoảng cách và còn lại 0,12 phần trăm. (c) Sai số 0,33 phần trăm của $\eta$ cho 0,49 phần trăm ở $e$, gấp năm lần một phần nghìn mà Millikan nêu. Lặp lại các giọt dầu không thể làm lộ ra nó, vì mọi giọt đều dùng cùng một $\eta$. Chỉ một độ bất định của $\eta$ trong bảng ngân sách mới cho thấy nó.
:::

::: answer exr:sys-rydberg
(a) $-5{,}35$. (b) Các lần điều chỉnh chung đại lượng vào, nên chung sai số. (c) $\lvert\zeta\rvert = 5{,}31$.
:::

::: solution exr:sys-rydberg
(a) $(3 - 351)/65 = -5{,}35$. (b) Mỗi lần điều chỉnh dùng phần lớn các đại lượng vào của lần trước, cùng các phổ hiđrô và cùng bán kính của proton. Các giá trị chung đại lượng vào thì chung sai số, nên sự khớp nhau của chúng không kiểm tra được gì. (c) $\lvert\zeta\rvert = 351/\sqrt{65^2 + 12^2} = 5{,}31$.
:::

::: answer exr:sys-tails
(a) 52 lần và $1{,}9 \times 10^{21}$ lần. (b) 0,160 và $4{,}29 \times 10^{-4}$. (c) Tỉ lệ vượt quá 3, không phải tỉ lệ vượt quá 10.
:::

::: solution exr:sys-tails
(a) Tại $z = 3$, thường hơn $0{,}14/0{,}0027 = 52$ lần. Tại $z = 10$, thường hơn $0{,}029/(1{,}5 \times 10^{-23}) = 1{,}9 \times 10^{21}$ lần. (b) Vượt quá 3: $\tfrac12(0{,}0027) + \tfrac12(0{,}317) = 0{,}160$. Vượt quá 10, nửa rộng cho $\tfrac12 P(\lvert Z \rvert > 3{,}33) = 4{,}29 \times 10^{-4}$, còn nửa hẹp không cho gì. (c) Nó giải thích được tỉ lệ vượt quá 3, 0,16 so với 0,14. Vượt quá 10 thì nó cho ít hơn 68 lần. Vậy một số sai số bị bỏ sót phải lớn gấp mười lần độ bất định đã nêu hoặc hơn: độ lớn của chúng trải trên một khoảng rộng.
:::

::: hint exr:sys-tails
Mỗi nửa góp một nửa tỉ lệ của riêng nó. Với nửa có độ lệch chuẩn 3, một sự bất đồng $z$ bằng $z/3$ theo đơn vị độ lệch chuẩn của chính nó.
:::

::: answer exr:sys-kj
(a) $1{,}018\,000\,109$ V. (b) Nó tăng $1{,}96 \times 10^{-7}$. (c) Các giá trị quy ước cho mọi phòng thí nghiệm cùng một kết quả, và điều đó quan trọng hơn độ lệch nhỏ.
:::

::: solution exr:sys-kj
(a) Vôn quy ước lớn hơn vôn SI theo thừa số $K_\mathrm{J\text{-}90}/K_\mathrm{J}$, vì $K_\mathrm{J\text{-}90}$ lớn hơn giá trị đúng $1{,}067 \times 10^{-7}$ lần giá trị của nó. Vậy pin có $1{,}018 \times (1 + 1{,}067 \times 10^{-7})$ V $= 1{,}018\,000\,109$ V, nhiều hơn 0,109 µV. (b) $V^2$ tăng $2 \times 1{,}067 \times 10^{-7}$ và $R$ tăng $1{,}78 \times 10^{-8}$, nên công suất tăng $1{,}96 \times 10^{-7}$. (c) Hai hiệu ứng tái tạo vôn và ôm tốt hơn nhiều so với khả năng liên hệ chúng với SI. Mọi phòng thí nghiệm nhận cùng một kết quả từ các giá trị quy ước, và sự thống nhất đó quan trọng hơn độ lệch nhỏ.
:::
