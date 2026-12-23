---
title: "Bài tập"
source: content/T1-thermal-physics/08-entropy/exercises.md
source_hash: "021c26ab"
translator: agent
reviewed_by: ""
---

## Bất đẳng thức Clausius

::: exercise exr:ent-three-claims {level=1 kind=computation}
Ba máy làm việc theo chu trình. Máy A nhận \qty{800}{J} từ một vật ở \qty{500}{K} và nhả \qty{500}{J} cho một vật ở \qty{300}{K}. Máy B nhận \qty{800}{J} ở \qty{500}{K} và nhả \qty{450}{J} ở \qty{300}{K}. Máy C nhận \qty{300}{J} ở \qty{300}{K} và nhả \qty{300}{J} ở \qty{500}{K}. (a) Tìm $\sum Q_i/T_i$ cho mỗi máy. (b) Máy nào có thể tồn tại? (c) Máy nào vi phạm nguyên lí thứ hai theo phát biểu Clausius, thấy ngay mà không cần tính tổng?
:::

::: exercise exr:ent-solar {level=2 kind=computation}
Một nhà máy điện mặt trời thu nhiệt ở hai nhiệt độ. Trong một giờ, nó nhận \qty{60}{MJ} từ các gương ở \qty{600}{K} và \qty{40}{MJ} từ các tấm phẳng ở \qty{400}{K}. Nó nhả nhiệt thải vào một hồ nước ở \qty{290}{K}. (a) Tìm nhiệt lượng ít nhất mà hồ phải nhận, và công lớn nhất nhà máy có thể sinh ra. (b) Để bớt một đường ống, một kĩ sư cho nhiệt của các gương chảy sang các tấm phẳng trước, nên cả \qty{100}{MJ} đi vào động cơ ở \qty{400}{K}. Tìm công lớn nhất bây giờ. (c) Ở (b) không mất nhiệt lượng nào. Vậy cái gì đã mất?
:::

::: exercise exr:ent-fridge-formula {level=2 kind=derivation}
Một chiếc tủ lạnh lấy nhiệt lượng $Q_\mathrm{b}$ từ bình đun ở $T_\mathrm{b}$ và $Q_\mathrm{c}$ từ hộp lạnh ở $T_\mathrm{c}$. Nó nhả tất cả cho không khí ở $T_0$ và không tốn công. (a) Từ @eq:ent-clausius-sum, chứng minh rằng
$$ \frac{Q_\mathrm{c}}{Q_\mathrm{b}} \le \left(1 - \frac{T_0}{T_\mathrm{b}}\right)\frac{T_\mathrm{c}}{T_0 - T_\mathrm{c}} . $$
(b) Mỗi thừa số trong hai thừa số ấy là của máy nào? (c) Tìm giới hạn khi bình đun ở \qty{400}{K}, với hộp và không khí của @ex:ent-gas-fridge. (d) Khi bình đun nóng lên mãi, giới hạn ấy lớn tới bao nhiêu?
:::

## Entropy là hàm trạng thái

::: exercise exr:ent-up-down {level=1 kind=context}
Với mỗi trường hợp, hãy cho biết entropy của vật được nêu tăng, giảm hay không đổi. (a) Nước đông lại trong ngăn đá. (b) Khí bị nén chậm trong một xilanh cách nhiệt hoàn toàn. (c) Mật ong bị khuấy trong một cái lọ cách nhiệt hoàn toàn. (d) Khí bị nén chậm ở nhiệt độ không đổi. (e) Khí trong một động cơ nhiều ma sát, sau trọn một chu trình.
:::

::: exercise exr:ent-third-path {level=2 kind=computation}
Đưa khối khí ở @fig:ent-two-paths từ A tới B theo đường thứ ba (@fig:ent-exr-path). Trước hết nó giãn chậm từ \qty{2.5}{L} đến \qty{5.0}{L} mà không trao đổi nhiệt. Sau đó nó nóng lên ở thể tích không đổi tới \qty{450}{K}. Lấy $\gamma = 1{,}40$ và $C_V = \qty{2.0785}{J/K}$. (a) Tìm nhiệt độ sau khi giãn. (b) Tìm nhiệt lượng khí nhận trên đường này, và so với hai đường trong bài. (c) Tìm $\int \delta Q/T$ dọc theo đường này.
:::

::: figure fig:ent-exr-path {fig=t1-08-exr-path width=0.7}
Đường thứ ba của @exr:ent-third-path. Đường đoạn nhiệt đi xuống từ A tới điểm C, rồi khí nóng lên từ C tới B. Hai đường của @fig:ent-two-paths được vẽ mảnh.
:::

::: exercise exr:ent-energy-of-s {level=3 kind=derivation}
Rút nhiệt độ từ @eq:ent-ideal-gas, rồi viết nội năng của khí lí tưởng theo $S$ và $V$. Lấy $U = C_VT$, và gọi năng lượng và thể tích của trạng thái đầu là $U_1$ và $V_1$. (a) Chứng minh rằng
$$ U = U_1 \left(\frac{V_1}{V}\right)^{\gamma - 1} e^{\Delta S/C_V} . $$
(b) Tìm $\partial U/\partial S$ ở $V$ không đổi, và chứng minh rằng nó là $T$. (c) Tìm $-\partial U/\partial V$ ở $S$ không đổi, và chứng minh rằng nó là $p$. (d) So với @eq:ent-fundamental. Hàm này chứa điều gì mà $U(T, V)$ không chứa?
:::

## Độ biến thiên entropy

::: exercise exr:ent-coffee {level=1 kind=computation}
Một cốc chứa \qty{0.25}{kg} cà phê ở \qty{80}{°C} đặt trong phòng ở \qty{20}{°C}. Cà phê nguội tới nhiệt độ phòng. Lấy $c$ của nước cho cà phê. (a) Tìm độ biến thiên entropy của cà phê. (b) Tìm độ biến thiên entropy của căn phòng, vẫn ở \qty{20}{°C}. (c) Có bao nhiêu entropy sinh ra?
:::

::: exercise exr:ent-two-warmings {level=1 kind=computation}
\qty{0.50}{mol} nitơ nóng lên từ \qty{300}{K} đến \qty{600}{K}. Lấy $C_{V} = \tfrac52 nR$ và $C_{p} = \tfrac72 nR$. (a) Tìm độ biến thiên entropy nếu thể tích không đổi, và nếu áp suất không đổi. (b) Khí đi giữa cùng hai nhiệt độ, vậy vì sao kết quả thứ hai lại lớn hơn?
:::

::: exercise exr:ent-trouton {level=2 kind=data source=lemmon2026}
Bảng dưới cho nhiệt độ sôi ở áp suất khí quyển và ẩn nhiệt hoá hơi của một mol của năm chất lỏng, lấy từ các bảng của NIST [@lemmon2026].

| Chất lỏng | Nhiệt độ sôi (K) | Ẩn nhiệt (kJ/mol) |
| --- | --- | --- |
| nitơ | 77,36 | 5,580 |
| metan | 111,67 | 8,195 |
| hexan | 341,87 | 28,881 |
| benzen | 353,22 | 30,752 |
| nước | 373,12 | 40,651 |

(a) Tìm entropy mà một mol của mỗi chất nhận thêm khi sôi. (b) Các ẩn nhiệt khác nhau tới bảy lần. Các entropy khác nhau bao nhiêu lần? (c) Hãy nêu một lí do vì sao bốn chất đầu gần nhau như thế, và vì sao nước đứng riêng. (d) Toluen, một chất cùng họ với benzen, sôi ở \qty{384}{K}. Ước lượng ẩn nhiệt của một mol toluen.
:::

::: exercise exr:ent-real-water {level=2 kind=data source=lemmon2026}
Nhiệt dung riêng của nước thay đổi một chút theo nhiệt độ. Các bảng của NIST cho \qty{4219}{J/(kg.K)} ở \qty{273.16}{K}, \qty{4184}{J/(kg.K)} ở \qty{293.16}{K}, \qty{4179}{J/(kg.K)} ở \qty{313.16}{K}, \qty{4185}{J/(kg.K)} ở \qty{333.16}{K} và \qty{4197}{J/(kg.K)} ở \qty{353.16}{K} [@lemmon2026]. (a) Tìm $c/T$ ở mỗi nhiệt độ. (b) Cộng chúng theo quy tắc hình thang để tìm entropy mà \qty{1.0}{kg} nước nhận thêm từ \qty{273.16}{K} đến \qty{353.16}{K}. (c) So với @eq:ent-heating và $c = \qty{4186}{J/(kg.K)}$. (d) Các bảng cho độ biến thiên này là \qty{1075.7}{J/K}. Số nào trong hai số gần hơn, và vì sao quy tắc hình thang cho kết quả quá lớn?
:::

::: exercise exr:ent-small-difference {level=2 kind=derivation}
Pha hai phần nước cùng khối lượng $m$, ở $T + d$ và $T - d$. (a) Từ @eq:ent-mixing, chứng minh rằng entropy sinh ra là $\Delta S = -mc\ln(1 - d^2/T^2)$. (b) Chứng minh rằng khi $d$ nhỏ, nó xấp xỉ $mc\,d^2/T^2$. (c) Thử lại với các số của @ex:ent-mixing. (d) Bạn giảm độ chênh nhiệt độ đi một nửa. Entropy sinh ra thay đổi thế nào?
:::

::: exercise exr:ent-otto-ts {level=2 kind=computation}
Một chu trình Otto lí tưởng dùng \qty{0.040}{mol} không khí với $\gamma = 1{,}40$ và tỉ số nén bằng 8. Không khí ở \qty{300}{K} trước khi nén và ở \qty{1800}{K} sau khi cháy. @fig:ent-exr-otto vẽ chu trình trên giản đồ $T$-$S$. (a) Tìm hai nhiệt độ còn lại. (b) Tìm bề rộng của chu trình trên trục $S$, một lần từ bước nhận nhiệt và một lần từ bước nhả nhiệt. (c) Tìm nhiệt lượng nhận vào, nhiệt lượng nhả ra và hiệu suất. (d) Dựa vào hình, hãy giải thích vì sao hiệu suất nhỏ hơn giá trị Carnot giữa \qty{1800}{K} và \qty{300}{K}.
:::

::: figure fig:ent-exr-otto {fig=t1-08-exr-otto width=0.7}
Chu trình Otto của @exr:ent-otto-ts trên giản đồ $T$-$S$. Hai đường đoạn nhiệt thẳng đứng. Hai bước nhận nhiệt và nhả nhiệt ở thể tích không đổi là hai đường cong, còn hình chữ nhật nét đứt là chu trình Carnot giữa hai nhiệt độ cao nhất và thấp nhất ấy.
:::
