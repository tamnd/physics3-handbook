---
title: Điều kiện cho đúng một đáp số
source: content/F4-mathematical-methods-for-physics-ii/06-pde/04-pde-conditions.md
source_hash: "6d9f3b83"
translator: agent
reviewed_by: ""
---

Riêng phương trình thì chưa dự đoán được nhiệt độ. Phương trình khuếch tán có vô số nghiệm: mọi đường thẳng, mọi chỗ lồi lan rộng ở @sec:pde-diffusion, và mọi tổng của chúng. Phương trình là quy tắc cho biết $u$ thay đổi ra sao, và quy tắc cần điểm khởi đầu và biên để tác động lên. Mục này hỏi dữ kiện nào chọn ra đúng một đáp số, và chứng tỏ chúng là đủ.

## Điều đã xảy ra lúc đầu

Số dữ kiện lúc đầu suy ra từ các đạo hàm theo thời gian. Phương trình khuếch tán có một đạo hàm theo thời gian, nên cần một điều kiện ban đầu, phân bố $u(x, 0)$ lúc đầu. Từ đó phương trình cho tốc độ $\partial u/\partial t$ tại mọi điểm, rồi cho phân bố kế tiếp, rồi phân bố sau nữa. Phương trình sóng có hai đạo hàm theo thời gian. Giống vật nặng trên lò xo cần vị trí và vận tốc, sợi dây cần dạng $u(x, 0)$ và vận tốc $\partial u/\partial t(x, 0)$. Nghiệm d'Alembert (@eq:pde-dalembert) dùng cả hai. Phương trình Laplace không chứa thời gian và không cần điều kiện ban đầu nào. Dữ kiện duy nhất nằm trên biên.

## Điều xảy ra ở biên

Ở biên có ba **loại điều kiện biên**, và @fig:pde-boundary-kinds vẽ mỗi loại một hình.

1. Giá trị: $u$ cho trước trên biên, gọi là điều kiện Dirichlet. Mặt áp vào bể nước đá lớn có $T = \qty{0}{°C}$, còn sợi dây buộc chặt hai đầu có $u = 0$ tại đó.
2. Thông lượng: độ dốc $\partial u/\partial n$ theo pháp tuyến hướng ra ngoài cho trước, gọi là điều kiện Neumann. Màng đốt nóng đưa \qty{200}{W/m^2} vào một mặt cho $-k\,\partial T/\partial n = \qty{-200}{W/m^2}$. Mặt cách nhiệt cho $\partial T/\partial n = 0$, và đầu tự do của sợi dây cũng vậy, khi đầu ấy gắn với vòng trượt trên thanh trơn.
3. Hỗn hợp của hai loại trên, gọi là điều kiện Robin. Định luật làm nguội Newton (F3, Chương 12) nói rằng một mặt mất nhiệt vào không khí tỉ lệ với độ chênh nhiệt độ của nó:
$$ -k\,\frac{\partial T}{\partial n} = h\,\bigl(T - T_\mathrm{a}\bigr) , $$ {#eq:pde-robin}
với không khí ở $T_\mathrm{a}$ và hệ số truyền nhiệt $h$ ở T1, Chương 5, tính bằng \unit{W/(m^2 K)}.

::: figure fig:pde-boundary-kinds {fig=f4-06-boundary-kinds width=1}
Ba loại điều kiện biên tại mặt $x = 0$ (trục đứng), với vật ở $x > 0$. (a) Giá trị: $u$ tại mặt cho trước (chấm). (b) Thông lượng: độ dốc tại mặt cho trước, ở đây bằng không, như ở mặt cách nhiệt (nét đứt). (c) Hỗn hợp: tiếp tuyến tại mặt (nét đứt) chạm mức không khí $u_\mathrm{a}$ ở khoảng cách $k/h$ bên ngoài mặt.
:::

Điều kiện hỗn hợp có một hình ảnh. Kéo dài tiếp tuyến của phân bố ra khỏi mặt. Theo @eq:pde-robin, độ dốc của tiếp tuyến bằng $h/k$ nhân độ chênh $T - T_\mathrm{a}$, nên tiếp tuyến chạm $T_\mathrm{a}$ ở khoảng cách $k/h$ bên ngoài mặt. Hai giới hạn cho lại các loại kia. Khi $h \to \infty$, khoảng cách co về không, và mặt lấy nhiệt độ không khí, đó là điều kiện giá trị. Khi $h \to 0$, khoảng cách tăng mãi, và tiếp tuyến nằm ngang, đó là mặt cách nhiệt. Đồng trong không khí lặng có $k/h \approx \qty{401}{W/(m.K)}/\qty{10}{W/(m^2 K)} = \qty{40}{m}$. Con số này lớn hơn nhiều so với kích thước của bất kì chi tiết đồng nào. Vì thế các mặt của chi tiết hoạt động như thể được cách nhiệt, và chi tiết giữ nhiệt độ gần đều trong khi nguội.

## Chỉ một đáp số

Hai phân bố khác nhau có thể cùng tuân theo một phương trình với cùng các điều kiện không? Giả sử $u_1$ và $u_2$ cùng tuân theo phương trình khuếch tán trên $0 \le x \le L$, với cùng phân bố ban đầu và cùng giá trị ở hai đầu. Hiệu $w = u_1 - u_2$ tuân theo cùng phương trình, vì phương trình tuyến tính. Hiệu bắt đầu bằng không và bằng không ở hai đầu. Đo độ lớn của hiệu bằng năng lượng $E(t) = \tfrac{1}{2}\int_0^L w^2\,\mathrm{d}x$. Lấy đạo hàm, dùng phương trình rồi tích phân từng phần:
$$ \frac{\mathrm{d}E}{\mathrm{d}t} = \int_0^L w\,\frac{\partial w}{\partial t}\,\mathrm{d}x = D\Bigl[w\,\frac{\partial w}{\partial x}\Bigr]_0^L - D\int_0^L \Bigl(\frac{\partial w}{\partial x}\Bigr)^2\,\mathrm{d}x . $$ {#eq:pde-energy}
Số hạng ở hai đầu bằng không, vì $w = 0$ ở hai đầu, còn số hạng cuối không thể dương. Vậy $E$ không bao giờ tăng. Nó bắt đầu bằng không và không thể âm, nên giữ nguyên bằng không, và $w = 0$ ở mọi nơi: $u_1 = u_2$. Số hạng ở hai đầu cũng triệt tiêu với hai điều kiện thông lượng, khi $\partial w/\partial x = 0$. Điều kiện hỗn hợp làm nó bằng $-(Dh/k)\,w^2$ ở mỗi đầu, điều này chỉ giúp thêm.

@fig:pde-energy theo dõi một hiệu không bắt đầu bằng không, như khi hai phân bố ban đầu khác nhau chút ít. Năng lượng của hiệu giảm ở mọi thời điểm. Vậy sai số nhỏ trong dữ kiện vẫn nhỏ, và cùng lập luận cho đúng một đáp số cũng cho một đáp số ổn định.

::: figure fig:pde-energy {fig=f4-06-energy width=1}
Năng lượng của hiệu giảm dần. (a) Hiệu $w$ bắt đầu là khối cao $1$ trên $0{,}3 < x/L < 0{,}7$, bằng không ở hai đầu. Nó được vẽ tại các thời điểm $s = Dt/L^2 = 0$, $0{,}01$, $0{,}03$ và $0{,}1$. Giá trị ở giữa giảm xuống $0{,}843$, $0{,}585$ và $0{,}279$. (b) Năng lượng $E = \tfrac{1}{2}\int w^2\,\mathrm{d}x$ tính theo phần của giá trị ban đầu (màu nhấn). Nó giảm ở mọi thời điểm, còn $0{,}097$ tại $s = 0{,}1$.
:::

Phương trình sóng có năng lượng riêng, $E = \tfrac{1}{2}\int \bigl((\partial w/\partial t)^2 + c^2(\partial w/\partial x)^2\bigr)\,\mathrm{d}x$. Với hai đầu cố định hay tự do, năng lượng này không đổi. Hiệu bắt đầu với dạng bằng không và vận tốc bằng không có $E = 0$ và giữ nguyên như vậy, nên $w = 0$. Cả hai điều kiện ban đầu đều có mặt trong $E$, vì thế phương trình sóng cần cả hai.

Phương trình Laplace đi theo cùng hướng đó nhưng không có thời gian. Cho $u_1$ và $u_2$ tuân theo phương trình trong một miền và nhận cùng giá trị trên biên của miền. Hiệu $w$ điều hòa và bằng không trên biên. Định lí divergence cho
$$ \iint |\nabla w|^2\,\mathrm{d}A = \oint w\,\frac{\partial w}{\partial n}\,\mathrm{d}s - \iint w\,\nabla^2 w\,\mathrm{d}A = 0 . $$
Vậy $\nabla w = 0$, và $w$ là hằng số, bằng không trên biên, nên bằng không ở mọi nơi. Với tấm của @eq:pde-plate, vốn không có biên ở xa, điều kiện $T$ tiến tới \qty{20}{°C} ở xa đóng vai trò biên ấy.

## Quá ít điều kiện, hay quá nhiều

Thiếu một điều kiện, hay thừa một điều kiện, đều làm hỏng đáp số. Chỉ cho thông lượng trên toàn bộ biên và không gì khác, đó là bài toán Neumann thuần túy. Khi đó lập luận trên kết thúc với $\nabla w = 0$, nên $w$ là hằng số, không nhất thiết bằng không. Đáp số chỉ xác định sai khác một hằng số: $T$ và $T + \qty{5}{K}$ có cùng thông lượng. Trạng thái dừng còn đòi các thông lượng phải cân bằng. Lấy tích phân @eq:pde-laplace trên miền, và định lí divergence cho $\oint \partial u/\partial n\,\mathrm{d}s = 0$. Nếu tấm nhận vào \qty{3}{W} và mất \qty{2}{W}, nó nóng lên mãi và không bao giờ đạt trạng thái dừng, như @exr:pde-neumann tính.

Quá nhiều điều kiện cũng gây hại. Cho phương trình Laplace trong $x > 0$ cả giá trị lẫn độ dốc trên đường $x = 0$, như với sóng. Lấy $u(0, y) = 0$ và $\partial u/\partial x(0, y) = \sin(ny)/n$. Nghiệm là $u = \sin(ny)\sinh(nx)/n^2$. Khi $n$ tăng, dữ kiện co lại, nhưng đáp số tại $x = 1$ phình ra. Với $n = 20$, độ dốc trên đường ấy nhiều nhất là $0{,}05$, trong khi $u$ tại $x = 1$ đạt $\sinh 20/400 = 6{,}0646 \times 10^5$.

## Đặt chỉnh

Năm 1902 Hadamard đặt câu hỏi bài toán loại này nào có ý nghĩa vật lí [@hadamard1902], và câu trả lời của ông nay mang tên ông. Bài toán là đặt chỉnh khi đáp số tồn tại, chỉ có một, và phụ thuộc liên tục vào dữ kiện. Khi đó thay đổi nhỏ trong dữ kiện chỉ gây thay đổi nhỏ trong đáp số. Thanh với phân bố ban đầu và một điều kiện ở mỗi đầu vượt qua cả ba phép thử. Chương 7 dựng đáp số cho thanh, còn lập luận năng lượng cho hai điều kia. Ví dụ vừa rồi không qua phép thử thứ ba.

Cho phương trình truyền nhiệt chạy ngược để thấy một thất bại khác. Biết nhiệt độ của thanh bây giờ, hãy tìm nó cách đây một lúc. Xuôi theo thời gian, mỗi mode sin $\sin(n\pi x/L)$ tắt dần theo $e^{-n^2\pi^2 Dt/L^2}$, nên ngược thời gian nó tăng theo cùng thừa số, và mode nhanh tăng nhanh nhất. Trong @fig:pde-backward, dữ kiện là $\sin(\pi x/L) + 10^{-4}\sin(10\pi x/L)$, gợn sóng nhỏ hơn xa mọi phép đo. Chạy ngược một khoảng $s = Dt/L^2 = 0{,}01$, mode chính tăng $1{,}1037$ lần còn gợn sóng tăng $e^{\pi^2} = 19334$ lần, tới biên độ $1{,}93$. Khi đó gợn sóng nhấn chìm đáp số. Với phần lớn dữ kiện, không hề có trạng thái trước nào. Lí do là phân bố có chỗ gãy không thể sinh ra từ sự làm trơn của khuếch tán. Phương trình truyền nhiệt quên quá khứ, và bài toán ngược thời gian là bài toán không đặt chỉnh.

::: figure fig:pde-backward {fig=f4-06-backward width=1}
Phương trình truyền nhiệt chạy ngược. (a) Dữ kiện bây giờ, $\sin(\pi x/L) + 10^{-4}\sin(10\pi x/L)$ (màu nhấn); không thấy được gợn sóng. (b) Phân bố lùi lại một khoảng $s = Dt/L^2 = 0{,}01$. Không có gợn sóng, nó là chỗ lồi trơn $1{,}1037\sin(\pi x/L)$ (nét đứt). Có gợn sóng (màu nhấn), gợn sóng đã tăng $19334$ lần tới biên độ $1{,}93$.
:::

::: check chk:pde-conditions
1. Thanh đang nguội, sợi dây được gảy và tấm ở trạng thái dừng cần bao nhiêu điều kiện ban đầu?
2. Một đầu của thanh nóng được bọc trong lớp xốp dày. Loại điều kiện biên nào đúng ở đó, và giá trị của nó là gì?
3. Tấm nhận vào \qty{2}{W} trên một cạnh và mất \qty{2}{W} trên cạnh khác. Các cạnh không có điều kiện nào khác. Tấm có bao nhiêu trạng thái dừng?
4. Mặt gạch với $k = \qty{0.72}{W/(m.K)}$ tiếp xúc không khí lặng với $h = \qty{8}{W/(m^2 K)}$. Tiếp tuyến của phân bố chạm nhiệt độ không khí ở bao xa bên ngoài mặt?
:::
