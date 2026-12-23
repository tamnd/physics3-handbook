---
title: Xác nhận luật lan truyền
source: content/F2-measurement-and-uncertainty/11-monte-carlo/06-mcp-validation.md
source_hash: "3c0a8fe5"
translator: agent
reviewed_by: ""
---

Luật lan truyền cho kết quả nhanh, và nó cho một hệ số độ nhạy và một phần đóng góp cho mỗi đầu vào, điều mà mô phỏng không cho. Vì vậy cần biết khi nào có thể tin luật lan truyền đối với một mô hình cho trước. JCGM 101 trả lời bằng một phép kiểm tra so với một lần chạy Monte Carlo, ở một dung sai số trị đã nêu [@jcgm2008mc].

## Phép kiểm tra

Hãy chạy mô phỏng với đủ số lần thử để các kết quả của nó chính xác tới một phần năm dung sai $\delta$ của @eq:mcp-tolerance. Tìm ước lượng $y$ của luật lan truyền và khoảng 95 phần trăm $y \pm U_p$ của nó, trong đó $U_p = 1{,}96\,u(y)$ với một đầu ra có phân bố chuẩn. Tìm cả khoảng đối xứng của mô phỏng, từ $y_\mathrm{low}$ đến $y_\mathrm{high}$. Sau đó so sánh hai cặp đầu:
$$ d_\mathrm{low} = \lvert y - U_p - y_\mathrm{low} \rvert , \qquad d_\mathrm{high} = \lvert y + U_p - y_\mathrm{high} \rvert . $$ {#eq:mcp-validation}
Luật lan truyền được xác nhận khi cả hai hiệu đều không vượt quá $\delta$, lấy từ $u(y)$ với số chữ số sẽ được báo cáo. Khi đó nó phù hợp cho mô hình này, các đầu vào này và dung sai này, và không gì hơn. Một thay đổi của độ bất định của một đầu vào, hoặc của dung sai, cần một phép kiểm tra mới.

Vì sao lại so sánh các khoảng chứ không so sánh các độ bất định chuẩn? Một khoảng phụ thuộc vào cả hình dạng lẫn độ trải. Các điện trở của @ex:mcp-resistors có $u$ đúng theo luật lan truyền, nhưng $d_\mathrm{low} = \qty{0.048}{\ohm}$ và $d_\mathrm{high} = \qty{0.049}{\ohm}$. Với $u = \qty{0.82}{\ohm}$ lấy hai chữ số, $\delta = \qty{0.005}{\ohm}$, và luật lan truyền không đạt. Với một chữ số, $u = \qty{0.8}{\ohm}$, $\delta = \qty{0.05}{\ohm}$, và nó đạt, nhưng sát nút.

## Các ví dụ của JCGM 101

JCGM 101 kiểm tra luật lan truyền trên tổng $Y = X_1 + X_2 + X_3 + X_4$ của bốn đầu vào độc lập có kì vọng bằng không [@jcgm2008mc]. Với bốn đầu vào có phân bố Gauss với độ lệch chuẩn 1, luật lan truyền là chính xác, và cả hai phương pháp cho khoảng từ $-3{,}92$ đến $+3{,}92$. Với bốn phân bố chữ nhật có độ lệch chuẩn 1, luật lan truyền cho $u(y) = 2{,}00$ và cùng khoảng đó, còn mô phỏng cho từ $-3{,}88$ đến $+3{,}88$. Nửa độ rộng chính xác là $2\sqrt{3}\,[2 - (3/5)^{1/4}] = 3{,}879$. Với $\delta = 0{,}05$, luật lan truyền đạt trong một lần chạy thích nghi của JCGM 101, với các $d$ bằng 0,04 và 0,03. Nó không đạt trong một lần chạy khác, ở đó cả hai được in là 0,05, vậy ít nhất một hiệu lớn hơn thế một chút. Đó là một trường hợp nằm ở ranh giới.

Điều gì xảy ra khi một đầu vào chiếm ưu thế? Hãy làm hình chữ nhật thứ tư rộng gấp mười lần, với độ lệch chuẩn 10. Luật lan truyền cho $u(y) = 10{,}1$ và khoảng từ $-19{,}9$ đến $+19{,}9$. Mô phỏng cho từ $-17{,}0$ đến $+17{,}0$, vì hình chữ nhật rộng chiếm ưu thế và hình dạng của nó truyền sang $Y$. Cả hai hiệu đều vào khoảng 2,9, vượt xa $\delta = 0{,}5$, nên luật lan truyền không đạt khi lấy hai chữ số. Với một chữ số, $\delta = 5$, và nó đạt.

Một lần chạy $10^6$ lần thử ở đây tái tạo cả hai trường hợp. Bốn hình chữ nhật bằng nhau cho khoảng từ $-3{,}877$ đến $+3{,}873$, nên $d_\mathrm{low} = 0{,}043$ và $d_\mathrm{high} = 0{,}047$, nằm trong $\delta = 0{,}05$ với một biên nhỏ. Hình chữ nhật rộng cho từ $-17{,}001$ đến $+17{,}032$ so với $\pm 19{,}891$, nên $d = 2{,}89$ và 2,86.

Một ví dụ thứ ba của JCGM 101 cho thấy trường hợp xấu nhất. Khi hiệu chuẩn một máy đo công suất vi ba, một tổn hao $\delta Y = X_1^2 + X_2^2$ phụ thuộc vào hai phần của một hệ số phản xạ. Cả hai được ước lượng bằng 0, mỗi phần với $u = 0{,}005$. Tại không, cả hai độ dốc đều triệt tiêu, nên luật lan truyền cho $\delta y = 0$ với $u = 0$, tức là một tổn hao được biết chính xác. Mô phỏng cho giá trị trung bình $50 \times 10^{-6}$, độ bất định chuẩn $50 \times 10^{-6}$ và khoảng ngắn nhất từ 0 đến $150 \times 10^{-6}$ [@jcgm2008mc]. Không dung sai nào có thể xác nhận một luật lan truyền cho kết quả bằng không.

## Tòa tháp và con lắc

@fig:mcp-validation đặt các trường hợp của chương này trên cùng một thang, dưới dạng $d/\delta$ ứng với đầu có hiệu lớn hơn. Tòa tháp không đạt khi lấy hai chữ số ngay cả ở 30 độ, nơi $\delta = \qty{0.005}{m}$ và $d_\mathrm{low} = \qty{0.0094}{m}$. Nó đạt khi lấy một chữ số ở 30 độ, nhưng không đạt ở 60 và 80 độ với cả hai số chữ số. Con lắc của bài thực hành đạt khi lấy một chữ số và không đạt khi lấy hai chữ số, như @sec:mcp-milestone-lab cho thấy.

::: figure fig:mcp-validation {fig=f2-11-validation width=1}
Phép kiểm tra xác nhận của JCGM 101 cho các trường hợp của chương này. (a) Tổng của bốn hình chữ nhật, trong đó một hình rộng gấp mười lần, từ $10^6$ lần thử mô phỏng. Biểu đồ tần suất chạy từ $-30$ đến $+30$, phẳng ở giữa với hai sườn dốc xuống, và mật độ chuẩn của luật lan truyền là một đường cong. Các thanh bên dưới đánh dấu khoảng của luật lan truyền, $\pm 19{,}89$, và khoảng của mô phỏng, từ $-17{,}00$ đến $+17{,}03$. (b) Giá trị lớn hơn trong $d_\mathrm{low}$ và $d_\mathrm{high}$ theo đơn vị $\delta$ cho hai chữ số có nghĩa, trên thang logarit từ 0,1 đến 100. Nó cho thấy bảy trường hợp. Hai điện trở cho 9,7, bốn hình chữ nhật bằng nhau 0,93 và hình chữ nhật rộng 5,8. Tòa tháp cho 1,9 ở 30 độ, 16 ở 60 độ và 54 ở 80 độ, và con lắc cho 1,8. Một đường nét đứt tại 1 phân tách các trường hợp được xác nhận với các trường hợp không được xác nhận.
:::

## NIST Uncertainty Machine

Một chương trình tự viết có thể che giấu một lỗi. NIST Uncertainty Machine là một ứng dụng web miễn phí, nhận một mô hình và một phân bố cho mỗi đầu vào [@lafarge2015]. Nó chạy cả luật lan truyền lẫn một mô phỏng Monte Carlo, và báo cáo cả hai. Hãy nhập tòa tháp với $d$ có phân bố chuẩn, giá trị trung bình 10,00 và độ lệch chuẩn 0,02. Cho $\theta$ có phân bố chuẩn tính theo độ, giá trị trung bình 80,0 và độ lệch chuẩn 1,0, rồi nhập mô hình $d \tan(\pi\theta/180)$. Các khoảng của nó phải khớp với @tbl:mcp-tower trong phạm vi độ tản số trị của chúng. Các kết quả của nó cũng là kết quả mô phỏng, nên chúng thay đổi chút ít từ lần chạy này sang lần chạy khác.

::: check chk:mcp-validation
1. Luật lan truyền cho $y = 5{,}000$ với $u = 0{,}100$ và một đầu ra có phân bố chuẩn. Một mô phỏng cho khoảng từ 4,810 đến 5,205. Tìm $d_\mathrm{low}$ và $d_\mathrm{high}$, rồi xác nhận luật lan truyền với hai chữ số.
2. Vì sao JCGM 101 so sánh các khoảng thay vì các độ bất định chuẩn?
3. Một luật lan truyền đã được xác nhận với một chữ số cho tòa tháp ở 30 độ và $u(\theta) = 1{,}0^\circ$ được dùng ở 30 độ với $u(\theta) = 3^\circ$. Nó có còn được xác nhận không?
:::
