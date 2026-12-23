---
title: Phương pháp của JCGM 101
source: content/F2-measurement-and-uncertainty/11-monte-carlo/02-mcp-method.md
source_hash: "564c0f14"
translator: agent
reviewed_by: ""
---

Một mô phỏng mà người khác có thể lặp lại cần có quy tắc: số ngẫu nhiên lấy từ đâu, chạy bao nhiêu lần thử, và báo cáo những gì. JCGM 101 đặt ra các quy tắc đó theo một thứ tự xác định [@jcgm2008mc]. Mục này theo thứ tự đó với tòa tháp ở phần mở đầu.

## Các bước

@fig:mcp-flow cho thấy các bước dưới dạng một sơ đồ khối. Hai bước đầu thuộc về mọi phép đánh giá độ bất định: viết mô hình, và gán một phân bố cho mỗi đầu vào. Sau đó luật lan truyền rút gọn mỗi phân bố thành độ lệch chuẩn của nó. Phương pháp Monte Carlo giữ nguyên toàn bộ các phân bố và chạy các lần thử.

::: figure fig:mcp-flow {fig=f2-11-flow width=0.9}
Các bước của phương pháp Monte Carlo của JCGM 101 dưới dạng một sơ đồ khối gồm bảy hộp nối với nhau bằng các mũi tên. Từ trên xuống: (1) mô hình $Y = f(X_1, \dots, X_N)$; (2) một phân bố cho mỗi đầu vào; (3) số lần thử $M$; (4) $M$ lần rút của mỗi đầu vào; (5) $M$ giá trị của $Y$ từ mô hình; (6) các giá trị được sắp xếp; (7) ước lượng $\tilde{y}$, độ bất định chuẩn $u(\tilde{y})$ và một khoảng phủ. Một mũi tên ghi "chưa ổn định" chạy ngược từ hộp 7 về hộp 4.
:::

Khi được sắp xếp từ nhỏ nhất đến lớn nhất, $M$ đầu ra của hộp 6 cho một dạng rời rạc của hàm phân bố của $Y$. Giá trị ở vị trí $r$ có tỉ lệ $r/M$ các đầu ra bằng hoặc nhỏ hơn nó. @sec:mcp-coverage đọc các khoảng phủ từ danh sách đó. Vòng lặp từ hộp 7 về hộp 4 lặp lại các lần thử cho tới khi các kết quả thôi thay đổi, như phần cuối của mục này giải thích.

## Từ số ngẫu nhiên đến giá trị rút

Các số ngẫu nhiên đến từ đâu? Mỗi lần rút bắt đầu bằng một số ngẫu nhiên đều $U$, có khả năng như nhau rơi vào bất kì đâu giữa 0 và 1. Một chương trình tạo ra các số này theo một quy tắc cố định từ một giá trị khởi đầu, gọi là hạt giống, nên cùng một hạt giống lại cho đúng các số đó. Mô-đun random của Python dùng bộ sinh số ngẫu nhiên Mersenne Twister, MT19937 [@matsumoto1998]. Mọi mô phỏng của chương này đều đến từ bộ sinh đó, và @sec:mcp-misconceptions cho thấy một bộ sinh kém gây ra điều gì.

Ba quy tắc biến các số đều thành các phân bố của cuốn sách này. Một phân bố chữ nhật từ $a$ đến $b$ cần một số, còn một phân bố tam giác trên cùng miền đó cần hai số:
$$ x = a + (b - a)\,U , \qquad x = a + (b - a)\,\frac{U_1 + U_2}{2} . $$ {#eq:mcp-rect-tri}
Quy tắc thứ hai cộng hai phân bố chữ nhật, như các điện trở của @ex:mcp-resistors đã làm, và vì thế cho phân bố tam giác. Một phân bố Gauss cần hai số đều cho hai lần rút, theo quy tắc của Box và Muller [@box1958]:
$$ z_1 = \cos(2\pi U_1) \sqrt{-2 \ln(1 - U_2)} , \qquad z_2 = \sin(2\pi U_1) \sqrt{-2 \ln(1 - U_2)} . $$ {#eq:mcp-box-muller}
Hai giá trị $z_1$ và $z_2$ độc lập và có phân bố chuẩn tắc. Khi đó một đầu vào có phân bố chuẩn với ước lượng $x$ và độ bất định chuẩn $u$ là $x + u z$.

Đằng sau cả ba quy tắc là một quy tắc chung. Nếu $G$ là hàm phân bố của một đầu vào, liên tục và tăng, thì $x = G^{-1}(U)$ có phân bố $G$ (@exr:mcp-inverse). Với phân bố chữ nhật, $G^{-1}(U) = a + (b - a)\,U$ chính là quy tắc thứ nhất của @eq:mcp-rect-tri.

::: example ex:mcp-draws (Các giá trị rút từ số đều)
Một bộ sinh cho các số đều 0,731, 0,120 và 0,731. Biến số thứ nhất thành một điện trở của @ex:mcp-resistors, và hai số tiếp theo thành một lần thử của tòa tháp. Khoảng cách của nó có phân bố chuẩn quanh 10,00 m với $u = \qty{0.02}{m}$, và góc của nó có phân bố chuẩn quanh 80,0 độ với $u = 1{,}0$ độ.

*Ước lượng.* 0,731 nằm ở khoảng ba phần tư quãng đường đi lên trong miền từ 99 Ω đến 101 Ω, nên điện trở gần 100,5 Ω.

*Giải.* Theo @eq:mcp-rect-tri, $R_1 = \qty{99}{\ohm} + \qty{2}{\ohm} \times 0{,}731 = \qty{100.462}{\ohm}$. Theo @eq:mcp-box-muller với $U_1 = 0{,}120$ và $U_2 = 0{,}731$, căn bậc hai là $\sqrt{-2\ln 0{,}269} = 1{,}6206$. Vậy $z_1 = \cos(0{,}7540) \times 1{,}6206 = 1{,}1813$ và $z_2 = \sin(0{,}7540) \times 1{,}6206 = 1{,}1093$. Khoảng cách là $\qty{10.00}{m} + \qty{0.02}{m} \times z_1 = \qty{10.0236}{m}$ và góc là $80{,}0^\circ + 1{,}0^\circ \times z_2 = 81{,}109^\circ$. Chiều cao của lần thử này là $d\tan\theta = \qty{64.08}{m}$.

*Kiểm tra.* Cả hai $z$ đều nằm trong $\pm 2$, như 95 phần trăm các giá trị rút chuẩn. Tổng bình phương của chúng là $z_1^2 + z_2^2 = -2\ln 0{,}269 = 2{,}626$, bằng bình phương của căn bậc hai.

*Ý nghĩa.* Mỗi lần thử của tòa tháp dùng hai số đều, vì một cặp cho $z_1$ cho khoảng cách và $z_2$ cho góc. Một triệu lần thử dùng hai triệu số đều, và bộ sinh phải cho được chừng ấy số mà không có quy luật nào.
:::

@fig:mcp-draws kiểm tra ba quy tắc với $10^5$ lần rút cho mỗi quy tắc. Phân bố chữ nhật từ $-1$ đến $+1$ có độ lệch chuẩn $1/\sqrt{3} = 0{,}5774$, và các giá trị rút cho 0,5770. Phân bố tam giác trên cùng miền có $1/\sqrt{6} = 0{,}4082$, và các giá trị rút cho 0,4076. Các giá trị rút chuẩn tắc cho 0,9992.

::: figure fig:mcp-draws {fig=f2-11-draws width=1}
Các số ngẫu nhiên đều được biến thành các giá trị rút, $10^5$ giá trị rút mô phỏng trong mỗi hình, dưới dạng biểu đồ tần suất vẽ như mật độ, với mật độ chính xác là một đường cong. (a) Phân bố chữ nhật từ $-1$ đến $+1$ theo @eq:mcp-rect-tri: phẳng ở mức 0,5. (b) Phân bố tam giác từ $-1$ đến $+1$ từ hai số đều: một đỉnh bằng 1 tại không. (c) Phân bố chuẩn tắc theo @eq:mcp-box-muller: một hình chuông có đỉnh 0,40 tại không, từ $-4$ đến $+4$.
:::

## Bao nhiêu lần thử

Các lần thử quyết định độ chính xác số trị của các kết quả, và JCGM 101 nêu độ chính xác đó trước. Gọi $n_\mathrm{dig}$ là số chữ số có nghĩa cần báo cáo cho $u(\tilde{y})$, thường là 1 hoặc 2. JCGM 101 viết $u(\tilde{y})$ dưới dạng một số nguyên có $n_\mathrm{dig}$ chữ số nhân với $10^{\kappa}$. Dung sai số trị là một nửa đơn vị của chữ số cuối [@jcgm2008mc]:
$$ \delta = \tfrac{1}{2} \times 10^{\kappa} . $$ {#eq:mcp-tolerance}
Với tòa tháp, $u(\tilde{y}) = \qty{6.03}{m}$ báo cáo với hai chữ số là $60 \times 10^{-1}$ m, nên $\kappa = -1$ và $\delta = \qty{0.05}{m}$. Một kết quả là ổn định khi độ tản ngẫu nhiên của nó từ lần chạy này sang lần chạy khác nhỏ so với $\delta$.

Độ tản của trung bình là $u/\sqrt{M}$ (@sec:mcp-idea). Để giữ hai lần độ tản đó trong phạm vi $\delta$, tòa tháp cần $M \ge (2u/\delta)^2 = (2 \times 6{,}03/0{,}05)^2 = 58\,200$ lần thử. Các đầu của một khoảng 95 phần trăm tản nhiều hơn, vì ít đầu ra nằm ở đó. Với một đầu ra có phân bố chuẩn, mỗi đầu tản cỡ $2{,}7\,u/\sqrt{M}$, điều này nâng nhu cầu lên khoảng $4 \times 10^5$ lần thử (@exr:mcp-trials-needed).

::: figure fig:mcp-trials {fig=f2-11-trials width=1 interactive=mcp-trials}
Các chiều cao của tòa tháp của @fig:mcp-opening từ $M$ lần thử mô phỏng đầu tiên, dưới dạng biểu đồ tần suất vẽ như mật độ từ 30 m đến 100 m, với mật độ chuẩn của luật lan truyền là một đường cong. (a) $M = 100$: một biểu đồ tần suất lởm chởm. Trung bình của nó là 57,40 m, độ lệch chuẩn 5,59 m, và khoảng 95 phần trăm của nó chạy từ 47,74 m đến 70,92 m. (b) $M = 10^4$: hình dạng với đuôi dài bên phải xuất hiện; 57,24 m, 6,03 m, và từ 47,24 m đến 70,67 m. (c) $M = 10^6$: một biểu đồ tần suất trơn; 57,31 m, 6,03 m, và từ 47,22 m đến 70,74 m. Trong hình động, một thanh trượt đặt $M$ từ 100 đến $10^6$.
:::

@fig:mcp-trials cho thấy biểu đồ tần suất của tòa tháp dần được lấp đầy. Một trăm lần thử cho vị trí và một độ tản thô, $10^4$ lần thử cho thấy đuôi dài, và $10^6$ lần thử cho một đường cong trơn. JCGM 101 yêu cầu ít nhất $10^4/(1-p)$ lần thử cho một xác suất phủ $p$, tức là $2 \times 10^5$ cho 95 phần trăm. Nó lưu ý rằng $10^6$ lần thử thường cho một khoảng 95 phần trăm đúng tới một hoặc hai chữ số có nghĩa [@jcgm2008mc].

## Quy trình thích nghi

Quy tắc $M \ge (2u/\delta)^2$ cần biết $u$ trước khi chạy. Vậy làm sao chọn được $M$ trước lượt chạy? Quy trình thích nghi của JCGM 101 trả lời câu hỏi đó. Nó chạy các lần thử theo lô, chẳng hạn mỗi lô $10^4$ lần thử, và tính bốn kết quả $\tilde{y}$, $u(\tilde{y})$ và hai đầu khoảng từ mỗi lô. Sau $n_\mathrm{b}$ lô, mỗi kết quả có $n_\mathrm{b}$ giá trị, và trung bình của chúng tản cỡ
$$ s_\mathrm{b} = \sqrt{\frac{1}{n_\mathrm{b}(n_\mathrm{b} - 1)} \sum_{j=1}^{n_\mathrm{b}} \bigl(y^{(j)} - \bar{y}\bigr)^2} , $$ {#eq:mcp-adaptive}
trong đó $y^{(j)}$ là kết quả từ lô $j$ và $\bar{y}$ là trung bình của chúng. Lần chạy dừng khi $2s_\mathrm{b} \le \delta$ cho cả bốn kết quả, với $\delta$ tính từ $u(\tilde{y})$ của mọi lần thử cho tới lúc đó. Khi đó các kết quả được lấy từ toàn bộ các lần thử gộp lại.

Với tòa tháp, @fig:mcp-settle cho thấy bốn giá trị của $2s_\mathrm{b}$ giảm dần khi các lô cộng dồn. $2s_\mathrm{b}$ của $u(\tilde{y})$ nằm dưới $\delta = \qty{0.05}{m}$ từ lô 5 trở đi. $2s_\mathrm{b}$ của $\tilde{y}$ theo sau ở lô 13, và của đầu dưới từ lô 24. Đầu trên, nằm xa trong đuôi dài, ổn định sau cùng. $2s_\mathrm{b}$ của nó chỉ xuống dưới $\delta$ ở lô 56, sau $5{,}6 \times 10^5$ lần thử. Điều đó khớp với ước lượng $4 \times 10^5$ từ hình dạng chuẩn, được nâng lên do đuôi dài.

::: figure fig:mcp-settle {fig=f2-11-settle width=1}
Quy trình thích nghi cho tòa tháp mô phỏng, theo các lô $10^4$ lần thử. (a) Ước lượng cập nhật $\tilde{y}$ từ mọi lần thử cho tới lúc đó theo số lô $n_\mathrm{b}$, từ 1 đến 56. Một dải $\pm\delta = \pm \qty{0.05}{m}$ bao quanh giá trị cuối cùng 57,30 m. Chỉ điểm của lô đầu tiên nằm ngoài dải. (b) Hai lần độ lệch chuẩn $2s_\mathrm{b}$ của @eq:mcp-adaptive cho bốn kết quả theo $n_\mathrm{b}$ từ 2 đến 56, trên thang logarit. Một đường nét đứt đánh dấu $\delta$. Từ $n_\mathrm{b} = 3$ trở đi, đường cong của đầu trên của khoảng nằm cao nhất, và nó cắt đường nét đứt tại $n_\mathrm{b} = 56$, nơi lần chạy dừng lại.
:::

::: check chk:mcp-method
1. Biến $U = 0{,}25$ thành một giá trị rút từ phân bố chữ nhật từ 9,98 m đến 10,02 m, và biến $U_1 = 0{,}5$, $U_2 = 0{,}5$ thành hai giá trị rút chuẩn tắc.
2. Một lần chạy Monte Carlo cho $u(\tilde{y}) = \qty{0.0372}{mm}$. Tìm $\delta$ cho một và cho hai chữ số có nghĩa.
3. Vì sao các đầu của một khoảng 95 phần trăm cần nhiều lần thử hơn trung bình?
:::
