---
title: Các dạng khác
source: content/F2-measurement-and-uncertainty/02-reading-an-instrument/03-ins-other-shapes.md
source_hash: "7b1fb546"
translator: agent
reviewed_by: ""
---

Hình chữ nhật là dạng cho câu "ở đâu đó trong khoảng này, và tôi không biết gì hơn". Thường thì bạn biết nhiều hơn. Ba dạng khác bao gồm phần lớn các trường hợp mà người đọc GUM gặp, và mỗi dạng có số chia riêng của nó.

## Phân bố tam giác

Đọc một độ dài bằng một cái thước đặt tùy ý dọc theo một vật, bạn đọc hai vạch: mỗi đầu một vạch. Mỗi số đọc được làm tròn, và mỗi số có một sai số trải đều trên $\pm a$. Độ dài là hiệu của hai số đọc, và sai số của nó là hiệu của hai sai số. Hai sai số độc lập nếu không có gì liên kết vị trí của đầu này giữa các vạch với vị trí của đầu kia.

Hiệu chỉ đạt tới $\pm 2a$ khi cả hai sai số cùng ở cực trị, điều hiếm xảy ra, trong khi nhiều cặp cho một hiệu gần không. Mật độ của hiệu là một hình tam giác trên $[-2a, 2a]$, cao nhất tại không (@fig:ins-triangle). Đó là **phân bố tam giác**. Phương sai của nó là tổng hai phương sai, $a^2/3 + a^2/3 = 2a^2/3$, theo quy tắc cho các sai số độc lập (@eq:msr-u-difference). Viết theo nửa độ rộng của tam giác, $a_\mathrm{T} = 2a$, nó bằng $a_\mathrm{T}^2/6$, nên
$$ u = \frac{a_\mathrm{T}}{\sqrt{6}} \approx 0.408\, a_\mathrm{T} . $$ {#eq:ins-triangular}
Cùng số chia đó áp dụng cho mọi tam giác đối xứng quanh tâm của nó, bất kể nguồn gốc. Cũng hãy dùng nó khi bạn biết các biên và có lí do tốt để tin rằng các giá trị gần tâm có khả năng hơn các giá trị gần biên [@jcgm2008gum].

::: figure fig:ins-triangle {fig=f2-02-triangular-sum width=1 interactive=reading-difference}
Hiệu của hai số đọc. (a) Sai số ở mỗi đầu của một độ dài đọc trên thước, trải đều trên $\pm a$ với $a = 0{,}5$ mm. (b) Một biểu đồ tần suất của hiệu hai sai số cho 10 000 cặp mô phỏng, và hình tam giác có nửa độ rộng $2a = 1$ mm mà nó tiến tới. Trong hình động, các cặp được thêm vào từng cặp một, và độ lệch chuẩn của biểu đồ tần suất tiến tới $2a/\sqrt{6} = 0{,}41$ mm.
:::

::: example ex:ins-two-ends (Một độ dài đọc ở cả hai đầu)
Một cái thước có vạch chia mỗi milimét nằm dọc một mảnh bìa. Đầu trái nằm gần vạch 12 mm và đầu phải gần vạch 35 mm, mỗi đầu đọc đến vạch gần nhất. Tìm độ dài và độ bất định chuẩn của nó.

*Ước lượng.* Mỗi đầu có độ bất định chuẩn 0,29 mm (@ex:ins-ruler). Hai sai số độc lập cộng theo bình phương, nên độ dài có khoảng $\sqrt{2}$ lần giá trị đó, gần 0,4 mm.

*Độ dài.* $L = 35 - 12 = 23$ mm.

*Độ bất định chuẩn.* Hiệu của hai sai số làm tròn có phân bố tam giác với nửa độ rộng $a_\mathrm{T} = 2 \times 0{,}5 = 1$ mm. Theo @eq:ins-triangular,
$$ u(L) = \frac{\qty{1}{mm}}{\sqrt{6}} = \qty{0.408}{mm} , $$
và $L$ = 23,0(4) mm.

*Kiểm tra.* Cùng giá trị đó đến từ @eq:msr-u-difference: $\sqrt{0{,}289^2 + 0{,}289^2} = 0{,}408$ mm, với 0,289 mm giữ nguyên không làm tròn là $0{,}5/\sqrt{3}$. Điều kiện là tính độc lập. Khi một đầu được đặt đúng vào một vạch, đầu đó không còn làm tròn, như trong @ex:ins-ruler.
:::

## Phân bố hình chữ U

Một số đại lượng dao động giữa hai giới hạn. Nhiệt độ của một căn phòng có thể chạy từ 19 °C lên 21 °C rồi trở lại, chậm gần các điểm quay đầu và nhanh ở giữa. Đọc vào một thời điểm không liên quan đến chu trình, nó có khả năng ở gần một điểm quay đầu hơn là ở giữa. Với một dao động có dạng $x = r + a \sin\phi$, với pha $\phi$ trải đều, mật độ là
$$ p(x) = \frac{1}{\pi\sqrt{a^2 - (x - r)^2}} \quad \text{với } \lvert x - r \rvert < a , $$
cao ở cả hai đầu và thấp nhất ở tâm. Đó là **phân bố hình chữ U**, còn gọi là phân bố arcsin (@fig:ins-u-shaped). Trung bình của $\sin^2\phi$ trên một vòng trọn vẹn là $\tfrac12$, nên phương sai là $a^2/2$, và
$$ u = \frac{a}{\sqrt{2}} \approx 0.707\, a . $$ {#eq:ins-u-shaped}
Với căn phòng, $a = 1$ K và $u = 0{,}707$ K. Điều kiện là dao động có dạng hình sin và thời điểm đọc không liên quan đến nó.

::: figure fig:ins-u-shaped {fig=f2-02-u-shaped width=1}
Một đại lượng dao động. (a) Nhiệt độ của một căn phòng theo thời gian, một đường hình sin giữa 19 °C và 21 °C, với các chấm tại các số đọc mô phỏng lấy vào những thời điểm ngẫu nhiên; phần lớn các chấm nằm gần các điểm quay đầu. (b) Mật độ hình chữ U của các số đọc, cao tại 19 °C và 21 °C và thấp nhất tại 20 °C, có đánh dấu $u = a/\sqrt{2} = 0{,}71$ K.
:::

## Phân bố chuẩn, từ một giấy chứng nhận

Một giấy chứng nhận hiệu chuẩn (@sec:ins-calibration) thường nêu một độ bất định $U$ với một hệ số phủ $k$, như "$U = 0{,}02$ mm, $k = 2$". Ở đây $U$ là độ bất định mở rộng của Chương 13, một khoảng được dự định chứa khoảng 95 phần trăm xác suất, và $k$ là số độ bất định chuẩn trong nó. TCVN 6165:2009 gọi nó là *độ không đảm bảo đo mở rộng*. Vì $U$ bằng $k$ lần một độ bất định chuẩn,
$$ u = \frac{U}{k} . $$ {#eq:ins-normal}
Điều kiện là giấy chứng nhận nêu $k$. Nếu nó chỉ cho một xác suất, như 95 phần trăm, và nói rằng phân bố là chuẩn, hãy lấy $k = 1{,}96$ [@jcgm2008gum]. Với một "$\pm 0{,}02$ mm" trơ trọi, một hình chữ nhật với $a = 0{,}02$ mm là lựa chọn thận trọng.

## Dạng nào, và nó quan trọng đến đâu

@fig:ins-shapes vẽ bốn dạng với cùng một nửa độ rộng $a$. Với dạng chuẩn, $a$ được lấy là biên chứa 99,7 phần trăm, nên $u = a/3$. Các số chia chạy từ $\sqrt{2}$ đến 3. Giữa hai dạng bạn sẽ dùng nhiều nhất, hình chữ nhật và tam giác, $u$ thay đổi $\sqrt{2} = 1{,}4$ lần. Một dạng sai gây hại ít hơn một nửa độ rộng sai, nên hãy dành sự cẩn thận cho $a$ trước.

::: figure fig:ins-shapes {fig=f2-02-shapes width=1 interactive=uncertainty-shapes}
Bốn mật độ có cùng nửa độ rộng $a$: chữ nhật ($u = a/\sqrt{3} = 0{,}577a$), tam giác ($u = a/\sqrt{6} = 0{,}408a$), hình chữ U ($u = a/\sqrt{2} = 0{,}707a$) và chuẩn với 99,7 phần trăm nằm trong $\pm a$ ($u = a/3$). Trên mỗi mật độ, dải $\pm u$ được tô màu. Trong hình động, người đọc chọn một dạng, và dải cùng giá trị của $u$ thay đổi theo.
:::

::: check chk:ins-shapes
1. Hai nhiệt kế làm tròn đến 0,1 °C chỉ 21,4 °C và 21,6 °C. Tìm độ bất định chuẩn của hiệu khi độ phân giải là thành phần duy nhất.
2. Một điện áp xoay chiều dao động hình sin giữa $-0{,}5$ V và $+0{,}5$ V, và bạn lấy mẫu nó vào một thời điểm ngẫu nhiên. Tìm độ lệch chuẩn của các mẫu.
3. Một giấy chứng nhận cho $U = 0{,}6$ g với $k = 2$. Tìm $u$. Bạn sẽ lấy gì nếu nó cho $\pm 0{,}6$ g và không gì hơn?
:::
