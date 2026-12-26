---
title: Áp suất từ các phân tử
source: content/T1-thermal-physics/02-the-ideal-gas/03-gas-kinetic-pressure.md
source_hash: "1f9805dd"
translator: agent
reviewed_by: ""
---

Vì sao chất khí lại đẩy lên thành bình? Các định luật chất khí không trả lời được. Chúng chỉ tả chất khí từ bên ngoài, bằng đồng hồ đo, cây thước và nhiệt kế. Năm 1738, Daniel Bernoulli đưa ra câu trả lời: lực đẩy ấy là va chạm của vô số hạt nhỏ. Năm 1857, Rudolf Clausius biến ý tưởng này thành phép tính [@clausius1857]. **Thuyết động học chất khí** giải thích các tính chất của chất khí từ chuyển động của phân tử và các định luật cơ học. Mục này dùng thuyết ấy để tìm áp suất.

## Mô hình

Không ai theo dõi được từng phân tử của chất khí. Vì thế thuyết động học bắt đầu từ một mô hình đơn giản, với năm giả thiết:

1. Chất khí gồm một số rất lớn $N$ phân tử giống nhau, mỗi phân tử có khối lượng $m$.
2. Các phân tử nhỏ so với khoảng trống giữa chúng.
3. Giữa các va chạm, một phân tử không chịu lực nào, và chuyển động thẳng với tốc độ không đổi.
4. Phân tử bật khỏi thành bình một cách đàn hồi, như quả bóng nảy trên sàn cứng, nên sau va chạm tốc độ vẫn như cũ.
5. Các phân tử chuyển động theo mọi hướng như nhau, và chất khí như nhau ở mọi phần của hộp.

Mỗi giả thiết là một phỏng đoán về bản chất phân tử, và cuối mục sẽ xét xem từng giả thiết tốt đến đâu. Có một điều ta cố ý bỏ qua là trọng lượng của phân tử. Trong hộp cao \qty{1}{m}, nó chỉ làm áp suất không khí ở đáy và ở đỉnh chênh nhau khoảng một phần 9000.

## Một phân tử trong một hộp

Hãy bắt đầu từ trường hợp đơn giản nhất. Đặt một phân tử vào hộp lập phương cạnh $L$, các cạnh nằm dọc theo các trục $x$, $y$ và $z$ (@fig:gas-box). Vận tốc phân tử có các thành phần $v_x$, $v_y$ và $v_z$. Ta để ý thành bên phải, tại $x = L$. Phân tử va vào thành ấy rồi bật ra. Thành chỉ đẩy theo phương $x$, nên va chạm đổi chiều $v_x$ mà giữ nguyên $v_y$ và $v_z$. Động lượng theo phương $x$ đổi từ $m v_x$ thành $-m v_x$, tức là biến thiên $-2 m v_x$. Theo định luật 3 Newton, phân tử truyền cho thành động lượng $2 m v_x$.

::: figure fig:gas-box {fig=t1-02-box width=1 interactive=gas-box}
(a) Một phân tử trong một hộp lập phương cạnh $L$. Tại thành bên phải, thành phần $v_x$ của nó đổi chiều, còn $v_y$ thì không; thành nhận động lượng $2 m v_x$. Giữa hai lần va vào thành đó, phân tử đi qua hộp rồi quay lại, một quãng đường $2L$ theo phương $x$. (b) Nhiều phân tử trong cùng hộp đó, chuyển động theo mọi hướng.
:::

Bao lâu sau nó quay lại? Phân tử bay sang thành bên trái rồi trở về. Va chạm với bốn thành kia không làm đổi chuyển động theo phương $x$. Vậy giữa hai lần va vào thành bên phải, phân tử đi quãng $2L$ theo phương $x$ với tốc độ $|v_x|$, mất thời gian $2L/|v_x|$. Xét trong thời gian dài, cứ mỗi khoảng ấy thành lại nhận động lượng $2 m |v_x|$ một lần, nên lực trung bình lên thành là
$$ F = \frac{2 m |v_x|}{2L/|v_x|} = \frac{m v_x^2}{L} . $$ {#eq:gas-one-force}

Lực này không phải là cú đẩy đều. Mỗi va chạm chỉ diễn ra trong chốc lát, còn giữa các va chạm thì thành không chịu lực gì. Lực trung bình là động lượng truyền trong mỗi đơn vị thời gian, giống lực của mưa đá dội lên mái nhà.

::: example ex:gas-one-molecule (Một phân tử nitơ)
Một phân tử nitơ khối lượng \qty{4.65e-26}{kg} chuyển động trong một hộp cạnh \qty{0.10}{m} với $v_x = \qty{500}{m/s}$. Tìm động lượng truyền cho thành bên phải ở mỗi lần va chạm, thời gian giữa hai lần va chạm, và lực trung bình.

*Giải.* Mỗi lần va chạm truyền $2 m v_x = 2 \times \qty{4.65e-26}{kg} \times \qty{500}{m/s} = \qty{4.65e-23}{kg m/s}$. Thời gian giữa hai lần va chạm là $2L/v_x = \qty{0.20}{m} / \qty{500}{m/s} = \qty{4.0e-4}{s}$. Theo @eq:gas-one-force, lực trung bình là
$$ F = \frac{\qty{4.65e-26}{kg} \times (\qty{500}{m/s})^2}{\qty{0.10}{m}} = \qty{1.16e-19}{N} . $$
*Kiểm tra.* Động lượng của mỗi lần va chạm chia cho thời gian giữa hai lần va chạm là $\qty{4.65e-23}{kg m/s} / \qty{4.0e-4}{s} = \qty{1.16e-19}{N}$, cùng một kết quả. Hộp không khí cỡ này chứa $2{,}5 \times 10^{22}$ phân tử. Gộp lại, chúng cho đúng bậc độ lớn của lực không khí, \qty{1000}{N} lên thành có diện tích $\qty{0.01}{m^2}$.
:::

## Nhiều phân tử

Một phân tử chỉ cho lực rất nhỏ, mà chất khí thì có vô số phân tử. Vậy ta cho $N$ phân tử vào hộp. Mỗi phân tử tác dụng lên thành lực trung bình theo @eq:gas-one-force, với $v_x$ riêng, nên lực tổng cộng là
$$ F = \frac{m}{L} \left( v_{x1}^2 + v_{x2}^2 + \dots + v_{xN}^2 \right) = \frac{N m \overline{v_x^2}}{L} , $$
trong đó $\overline{v_x^2}$ là trung bình của $v_x^2$ trên các phân tử. Chú ý thứ tự: bình phương trước, rồi mới lấy trung bình. Bản thân $v_x$ có trung bình bằng không, vì số phân tử bay sang trái bằng số bay sang phải. Còn trung bình của bình phương thì khác không.

Áp suất là lực chia cho diện tích $L^2$ của thành, và $L^3$ là thể tích $V$:
$$ p = \frac{N m \overline{v_x^2}}{V} . $$
Nhưng ta cần tốc độ, chứ không chỉ một thành phần. Tốc độ $v$ của phân tử thỏa mãn $v^2 = v_x^2 + v_y^2 + v_z^2$, do đó $\overline{v^2} = \overline{v_x^2} + \overline{v_y^2} + \overline{v_z^2}$. Theo giả thiết 5, không hướng nào đặc biệt. Vậy ba trung bình bằng nhau, và $\overline{v_x^2} = \tfrac13 \overline{v^2}$. Khi đó
$$ pV = \tfrac13 N m \overline{v^2} . $$ {#eq:gas-kinetic-pressure}
Đây là kết quả của Clausius. Nói bằng lời: áp suất nhân thể tích bằng hai phần ba tổng động năng $\tfrac12 N m \overline{v^2}$ mà các phân tử có nhờ chuyển động từ chỗ này sang chỗ khác.

Nhưng phép tính đã bỏ qua va chạm giữa các phân tử với nhau. Liệu chúng có làm hỏng kết quả? Không. Va chạm giữa hai phân tử bảo toàn động lượng. Trong chất khí ở trạng thái cân bằng, kiểu chuyển động nào bị va chạm này lấy đi thì lại được va chạm khác tạo ra. Hình dạng hộp cũng không quan trọng. Chọn hình lập phương chỉ để các phép cộng dễ hơn.

Khối lượng riêng của chất khí là $\rho = N m / V$, nên @eq:gas-kinetic-pressure còn viết được là $p = \tfrac13 \rho \overline{v^2}$. Dạng này tiện, vì đồng hồ đo và cái cân cho ta áp suất và khối lượng riêng. Từ đó suy ra trung bình bình phương tốc độ phân tử, mà không cần nhìn thấy phân tử nào.

::: example ex:gas-air-speed (Tốc độ của các phân tử không khí)
Không khí ở \qty{20}{°C} và \qty{101.3}{kPa} có khối lượng riêng \qty{1.204}{kg/m^3}. Tìm $\sqrt{\overline{v^2}}$ của các phân tử không khí.

*Giải.* Từ $p = \tfrac13 \rho \overline{v^2}$,
$$ \sqrt{\overline{v^2}} = \sqrt{\frac{3p}{\rho}} = \sqrt{\frac{3 \times \qty{101300}{Pa}}{\qty{1.204}{kg/m^3}}} = \qty{502}{m/s} . $$
*Kiểm tra.* Đơn vị: một pascal là một niutơn trên một mét vuông, hay $\mathrm{kg/(m.s^2)}$, và chia cho $\mathrm{kg/m^3}$ thì được $\mathrm{m^2/s^2}$. Tốc độ này ngang máy bay phản lực nhanh, và lớn hơn tốc độ âm thanh trong chính không khí ấy, \qty{343}{m/s}. Vì sao hai tốc độ lại gần nhau như vậy? Mục sau sẽ trả lời.
:::

## Lực lên thành theo thời gian

Mưa đá dội lên mái nhà thì nghe lộp bộp, còn không khí đập vào cửa kính thì im lặng. Vậy lực của rất nhiều va chạm đều đến mức nào? Ở mỗi lúc, lại có một nhóm phân tử khác đang va vào thành. Trong không khí của căn phòng, mỗi giây có khoảng $2{,}9 \times 10^{23}$ phân tử va vào mỗi xentimét vuông của thành. Trong khoảng thời gian ngắn bất kì, số va chạm lên một diện tích luôn sát với giá trị trung bình. Nhờ đó lực đều đến nhiều chữ số. Còn trong khí loãng, hay trên diện tích nhỏ, lực đến thành từng xung riêng rẽ (@fig:gas-wall-force). Áp suất là trung bình của lực trong khoảng thời gian dài hơn nhiều so với thời gian giữa hai va chạm.

::: figure fig:gas-wall-force {fig=t1-02-wall-force width=1 interactive=gas-wall-hits}
Lực lên một phần nhỏ của thành theo thời gian, từ một mô phỏng các phân tử có thời điểm đến ngẫu nhiên và tốc độ ngẫu nhiên. (a) Một chất khí loãng: các xung riêng rẽ, mỗi xung ứng với một va chạm, cách nhau những khoảng dài. (b) Chất khí đặc hơn 100 lần. Các xung chồng lên nhau, và lực luôn sát giá trị trung bình (đường nét đứt), bằng áp suất nhân diện tích.
:::

Cũng cách đếm ấy giải thích vì sao đồng hồ đo nhạy bị nhiễu ở áp suất thấp, nơi va chạm thưa. Nó còn giải thích vì sao hạt bụi trong không khí cứ rung rinh. Hạt bụi bị va chạm từ mọi phía. Nhưng với hạt nhỏ, va chạm từ bên trái và bên phải không triệt tiêu nhau ở từng lúc. Robert Brown thấy chuyển động này của các hạt nhỏ năm 1827. Năm 1905, Albert Einstein dùng nó để đếm phân tử.

## Mô hình tốt đến đâu?

Mô hình chỉ tốt bằng các giả thiết của nó. Giả thiết nào cũng có chỗ sai, và ở đâu giả thiết sai thì định luật khí lí tưởng cũng sai ở đó.

- *Các phân tử nhỏ.* Phân tử nitơ có đường kính khoảng \qty{0.37}{nm}. Trong không khí của căn phòng, các phân tử chiếm một phần $6{,}6 \times 10^{-4}$ thể tích. Hai phân tử kề nhau cách nhau chừng mười lần kích thước phân tử. Ở áp suất lớn hơn 100 lần, chúng chiếm tới 7 % thể tích, và chất khí khó nén hơn mức định luật cho.
- *Không có lực giữa các va chạm.* Khi cách nhau vài lần đường kính, các phân tử hút nhau yếu. Lúc phân tử bay nhanh và ở xa nhau thì lực hút này chẳng đáng kể. Nhưng gần điểm ngưng tụ thì nó đáng kể, và kéo áp suất xuống thấp hơn mức định luật cho. Với nitơ ở nhiệt độ phòng, lực hút và kích thước gần như bù trừ nhau cho tới áp suất gấp 100 lần áp suất không khí. Chương 13 sẽ bàn về khí thực.
- *Va chạm đàn hồi với thành.* Thành bình thật gồm những nguyên tử luôn dao động. Phân tử có thể dính vào thành trong chốc lát, rồi rời đi theo hướng khác, với tốc độ khác. Nhưng khi thành và chất khí cùng nhiệt độ, thành nhận vào bao nhiêu phân tử ở mỗi tốc độ thì trả lại bấy nhiêu. Tính trung bình thì va chạm vẫn như đàn hồi.
- *Nhiều phân tử.* Trong khí loãng, va chạm thưa, và lực đến thành từng xung. Khi đó áp suất là trung bình theo thời gian.
- *Các định luật Newton.* Mô hình còn ngầm cho rằng phân tử tuân theo cơ học cổ điển. Điều này đúng, vì phân tử đủ nặng và ở xa nhau. Với heli gần độ không tuyệt đối thì không còn đúng nữa, và vật lí lượng tử phải vào cuộc (Q1).

::: simulation sim:gas-gasbox (Một chất khí gồm các đĩa cứng, từng va chạm một) {sim=gasbox}
Chương trình `sims/T1/gasbox` kiểm tra giả thiết thứ nhất. Nó theo dõi 400 đĩa cứng bay qua lại trong một hộp vuông. Giữa hai va chạm, mỗi đĩa chạy theo một đường thẳng. Vì thế chương trình tính ngay thời điểm của va chạm kế tiếp, nhảy thẳng tới đó rồi cho hai đĩa vận tốc mới. Nó không cần bước thời gian. Trong mặt phẳng, định luật khí lí tưởng có dạng $pA = N k_\mathrm{B} T$. Ở đây $p$ là lực lên mỗi đơn vị chiều dài của thành, còn $A$ là phần diện tích mà tâm các đĩa tới được. Khi các đĩa phủ 0,25 % hộp, lực đẩy lên các thành cho $pA/(N k_\mathrm{B} T) = 1{,}005$, nghĩa là định luật đúng tới nửa phần trăm. Khi chúng phủ 5,1 %, tỉ số này là 1,109, và ở 21 % là 1,579. Đĩa chiếm chỗ nên va vào thành thường xuyên hơn các chất điểm. Bạn chọn số đĩa bằng cờ `-n`, độ dài lần chạy bằng `-time` và các hướng lúc đầu bằng `-seed`. Chương 14 dùng lại chương trình này để xét các tốc độ.
:::

Ở nơi mô hình đúng, @eq:gas-kinetic-pressure gắn áp suất với chuyển động của phân tử. Định luật khí lí tưởng lại gắn chính áp suất ấy với nhiệt độ. Vậy nhiệt độ hẳn phải nói lên điều gì đó về chuyển động. Mục sau sẽ tìm ra đó là điều gì.

::: check chk:gas-kinetic-pressure
1. Một phân tử va vào một thành theo phương pháp tuyến với tốc độ \qty{400}{m/s} và bật ngược lại với cùng tốc độ đó. Khối lượng của nó là \qty{5.3e-26}{kg}. Tìm động lượng truyền cho thành.
2. Trong @eq:gas-one-force, hộp được làm dài gấp đôi theo phương $x$. Lực trung bình của một phân tử thay đổi thế nào? Vì sao?
3. Ba phân tử có $v_x$ bằng $+300$, $-300$ và \qty{+600}{m/s}. Tìm giá trị trung bình của $v_x$ và giá trị trung bình của $v_x^2$.
4. Khối lượng riêng của một chất khí tăng gấp đôi trong khi trung bình bình phương tốc độ của các phân tử không đổi. Áp suất của nó thay đổi thế nào?
:::
