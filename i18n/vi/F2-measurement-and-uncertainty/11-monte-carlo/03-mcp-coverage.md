---
title: Khoảng phủ
source: content/F2-measurement-and-uncertainty/11-monte-carlo/03-mcp-coverage.md
source_hash: "73625afe"
translator: agent
reviewed_by: ""
---

Một độ bất định chuẩn là một con số, nhưng người đọc thường muốn một khoảng: đại lượng đo nằm giữa những giá trị nào, với một xác suất đã nêu? Với một đầu ra có phân bố chuẩn, câu trả lời là $\tilde{y} \pm 1{,}96\,u$ ở mức 95 phần trăm. Với mọi hình dạng khác, câu trả lời phải đến từ phân bố, và các đầu ra đã sắp xếp của mô phỏng cho ra nó.

## Hai khoảng từ các đầu ra đã sắp xếp

Một **khoảng phủ** là một khoảng chứa giá trị của đại lượng đo với một xác suất đã nêu, dựa trên thông tin đã dùng. Xác suất đó là **xác suất phủ** $p$, thường bằng 0,95 [@jcgm2012vim]. Sắp xếp $M$ đầu ra từ nhỏ nhất đến lớn nhất, $y_{(1)} \le y_{(2)} \le \dots \le y_{(M)}$. Một khoảng từ $y_{(r)}$ đến $y_{(r+q)}$ chứa một tỉ lệ $q/M$ của chúng. Nó là một khoảng 95 phần trăm khi $q = pM$, làm tròn tới một số nguyên. Vị trí bắt đầu $r$ nào cũng được, và có hai lựa chọn thường dùng [@jcgm2008mc].

- *Khoảng phủ đối xứng về xác suất* để lại cùng một tỉ lệ, $(1-p)/2$, của các đầu ra ở mỗi phía:
$$ y_\mathrm{low} = y_{(r)} , \qquad y_\mathrm{high} = y_{(r+q)} , \qquad q = pM , \qquad r = \tfrac{1}{2}(M - q) . $$ {#eq:mcp-symmetric}
Với $M = 10^6$ và $p = 0{,}95$, $q = 950\,000$ và $r = 25\,000$, nên hai đầu là $y_{(25\,000)}$ và $y_{(975\,000)}$.
- *Khoảng phủ ngắn nhất* lấy giá trị $r$ làm cho $y_{(r+q)} - y_{(r)}$ nhỏ nhất. Nó nằm ở nơi các đầu ra dày đặc nhất.

Với một đầu ra đối xứng có một đỉnh, hai khoảng trùng nhau. Với một đầu ra lệch, khoảng ngắn nhất dịch về phía đỉnh, và hai khoảng khác nhau.

::: example ex:mcp-intensity (Cường độ từ một mức)
Một chiếc điện thoại so mức của một âm với một mức tham chiếu và cho hiệu $\Delta L = 0{,}0$ dB, với $u(\Delta L) = 3{,}0$ dB, phân bố chuẩn. Tỉ số của các cường độ là $Y = I/I_\mathrm{ref} = 10^{\Delta L/10}$. Tìm các khoảng 95 phần trăm của nó theo luật lan truyền và theo $10^5$ lần thử mô phỏng.

*Ước lượng.* 3 dB ứng với một thừa số 2 về cường độ, nên ở mức 95 phần trăm tỉ số trải từ khoảng 1/4 đến khoảng 4. Dải đó bị lệch: tỉ số không thể xuống dưới không, nhưng có thể lên cao hơn 1 rất nhiều.

*Theo luật lan truyền.* $Y = 1$, với hệ số độ nhạy $c = \ln 10/10 = 0{,}2303$ trên một đêxiben tại $\Delta L = 0$. Vậy $u(Y) = 0{,}2303 \times 3{,}0 = 0{,}691$, và $Y \pm 1{,}96\,u$ chạy từ $-0{,}354$ đến 2,354. Đầu dưới là một cường độ mang giá trị âm, điều không thể tồn tại.

*Mô phỏng.* Các tỉ số mô phỏng có giá trị trung bình 1,263, trung vị 0,997 và độ lệch chuẩn 0,995. Khoảng đối xứng chạy từ 0,256 đến 3,847, và khoảng ngắn nhất từ 0,116 đến 3,113 (@fig:mcp-intervals). Khoảng ngắn nhất dài 2,997, còn khoảng đối xứng dài 3,591.

*Kiểm tra.* $\ln Y = (\ln 10/10)\,\Delta L$ có phân bố chuẩn với $\sigma = 0{,}691$. Vậy khoảng đối xứng của $Y$ có hai đầu $e^{\pm 1{,}96 \times 0{,}691} = 0{,}258$ và 3,87. Mô phỏng khớp với kết quả này trong phạm vi độ tản số trị của nó, khoảng 0,02 ở đầu trên.

*Ý nghĩa.* Luật lan truyền thất bại ở đây dù mô hình trơn, vì $u(\Delta L)$ trải trên một thừa số 2 của $Y$. Hãy báo cáo trung vị 1,00 hoặc giá trị trung bình 1,26, cùng với một trong hai khoảng và tên của nó.
:::

::: figure fig:mcp-intervals {fig=f2-11-intervals width=1 interactive=mcp-two-intervals}
Tỉ số cường độ $Y = 10^{\Delta L/10}$ của @ex:mcp-intensity từ $10^5$ mức mô phỏng, phân bố chuẩn quanh 0 dB với $u = 3{,}0$ dB. Biểu đồ tần suất, vẽ dưới dạng mật độ từ 0 đến 6, có đỉnh gần 0,6 và một đuôi dài về bên phải. Ba thanh ngang bên dưới nó đánh dấu các khoảng 95 phần trăm. Khoảng của luật lan truyền chạy từ $-0{,}354$ đến 2,354, khoảng đối xứng về xác suất từ 0,256 đến 3,847, và khoảng ngắn nhất từ 0,116 đến 3,113. Trong hình động, một thanh trượt đặt $u(\Delta L)$ từ 0,5 dB đến 5,0 dB.
:::

@fig:mcp-sorted cho thấy hai khoảng đến từ đâu. Các đầu ra đã sắp xếp, vẽ theo vị trí $r/M$ của chúng, tạo thành hàm phân bố của $Y$ xoay nằm nghiêng. Khoảng đối xứng cắt nó tại 0,025 và 0,975. Khoảng ngắn nhất trượt một cửa sổ có độ rộng 0,95 dọc theo trục $r/M$ cho tới khi độ tăng của đường cong trên cửa sổ đó nhỏ nhất. Điều đó xảy ra ở nơi đường cong phẳng nhất, tại $Y$ nhỏ, nơi các đầu ra dày đặc nhất.

::: figure fig:mcp-sorted {fig=f2-11-sorted width=1}
$10^5$ đầu ra mô phỏng đã sắp xếp $y_{(r)}$ của @ex:mcp-intensity theo vị trí $r/M$ của chúng, dưới dạng một đường cong đi lên, gần hai đầu của danh sách. (a) $r/M$ từ 0 đến 0,04, nơi đường cong bắt đầu tại 0,039. (b) $r/M$ từ 0,94 đến 1, nơi nó vọt lên dốc và ra khỏi hình phía trên 8. Các đường nét đứt tại $r/M = 0{,}025$ và 0,975 cắt đường cong tại 0,256 và 3,847, hai đầu của khoảng đối xứng. Các đường liền tại $r/M = 0{,}00099$ và 0,95099 cắt nó tại 0,116 và 3,113, hai đầu của khoảng ngắn nhất.
:::

## Nên báo cáo khoảng nào

Cả hai đều là khoảng 95 phần trăm cho cùng một đầu ra. Khoảng ngắn nhất là dải nhỏ nhất chứa 95 phần trăm các đầu ra. Nó hợp với một đầu ra lệch, và mật độ ở hai đầu của nó bằng nhau. Khoảng đối xứng dễ tính hơn và dễ so sánh hơn với luật lan truyền, vì khoảng của luật cũng đối xứng. Khi hai khoảng khác nhau, hãy nói bạn đưa ra khoảng nào. Khi đầu ra đối xứng, chúng khớp nhau trong phạm vi dung sai số trị, và việc chọn khoảng nào không quan trọng.

::: check chk:mcp-coverage
1. Một lượt chạy $M = 2 \times 10^5$ lần thử được sắp xếp. Các vị trí $r$ và $r + q$ nào cho khoảng đối xứng 95 phần trăm?
2. Vì sao không thể tìm khoảng ngắn nhất của một đầu ra lệch chỉ từ $\tilde{y}$ và $u(\tilde{y})$?
3. Trong @ex:mcp-intensity, bao nhiêu phần của các tỉ số mô phỏng nằm dưới đầu dưới của khoảng ngắn nhất?
:::
