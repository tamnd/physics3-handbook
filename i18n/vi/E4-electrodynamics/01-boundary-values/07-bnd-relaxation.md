---
title: Khay thật trên lưới
source: content/E4-electrodynamics/01-boundary-values/07-bnd-relaxation.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Hình trụ của @sec:bnd-cylinders đứng trong nước trải ra vô hạn. Khay của bài thực hành dài \qty{36}{cm} và rộng \qty{30}{cm}, và một lon \qty{73}{mm} chiếm một phần đáng kể của nó. Biên của khay có ba phần. Hai lá nhôm ở hai đầu là các mặt đẳng thế ở $\pm V_0/2$. Hai thành bên không cho dòng điện đi qua, nên trên đó $\partial V/\partial n = 0$. Lon có $V = 0$ nếu để trần, và có $\partial V/\partial n = 0$ nếu quấn băng dính. Theo @thm:bnd-first các điều kiện này xác định thế, nhưng không có công thức ngắn gọn nào thoả mãn tất cả. Một lưới trên máy tính thì làm được.

## Định luật Kirchhoff trên lưới

Phủ lên khay một lưới vuông bước $h$ và chia nước thành các ô vuông, mỗi ô bao quanh một nút. Giữa hai nút kề nhau, nước đóng vai một điện trở. Một ô nước vuông có độ sâu $d$ có cùng điện trở $1/(\sigma d)$ giữa hai cạnh đối diện, dù ô lớn hay nhỏ, nên mọi nhánh của lưới có cùng một điện trở. Định luật Kirchhoff về dòng điện nói rằng bốn dòng đi vào một nút có tổng bằng không, và với bốn điện trở bằng nhau thì thế của mỗi nút bằng trung bình cộng thế của bốn nút lân cận. Đó là công thức năm điểm của F4 (@eq:pde-five-point), và ở đây nó chính là mạch điện của nước.

Mỗi phần của biên đi vào mạch theo cách riêng của nó. Một nút trên lá nhôm được giữ ở $\pm V_0/2$. Một nút trên thành bên chỉ có nước ở một phía. Hai nhánh chạy dọc thành chứa một nửa lượng nước và mang một nửa dòng điện, nên thế của nút bằng trung bình của các nút lân cận, trong đó nút phía trong được tính hai lần. Điều đó giống như đặt một tấm gương ở thành khay. Một nút nằm trong lon để trần được giữ ở không. Ở chỗ một nhánh kết thúc trên mặt lon tròn, nhánh đó ngắn hơn $h$, và điện trở của nó nhỏ đi theo cùng tỉ lệ, nên công thức dùng độ dài thật của nhánh. Một nhánh đi vào lon quấn băng dính không mang dòng điện và bị bỏ đi.

## Phương pháp hồi phục, nhanh hơn

F4 đã giải lưới bằng phương pháp Jacobi, trong đó mỗi nút lấy trung bình các giá trị cũ của các nút lân cận (@sec:pde-grids). Trên một lưới $n$ bước, sai số chậm nhất giảm theo thừa số $\cos(\pi/n)$ sau mỗi lượt quét, nên cần cỡ $n^2$ lượt. Hai thay đổi làm nó nhanh hơn nhiều. Trong phương pháp Gauss-Seidel, mỗi nút dùng giá trị mới của các nút lân cận đã tính trong cùng lượt quét, và số lượt giảm đi một nửa. Trong phương pháp hồi phục quá mức, mỗi nút vượt qua giá trị trung bình, với thừa số $\omega$ nhân với độ thay đổi:
$$ V_{ij} \leftarrow V_{ij} + \omega\left(\bar{V}_{ij} - V_{ij}\right) , \qquad \omega = \frac{2}{1 + \pi/n} , $$ {#eq:bnd-sor}
trong đó $\bar{V}_{ij}$ là trung bình của các nút lân cận. Với giá trị $\omega$ này, sai số chậm nhất giảm theo thừa số cỡ $1 - 2\pi/n$ sau mỗi lượt, nên số lượt tăng theo $n$ chứ không theo $n^2$. Với khay có $h = \qty{1}{mm}$, một lưới $361 \times 301$ nút, phương pháp hồi phục quá mức cần 1144 lượt để đưa độ thay đổi lớn nhất xuống dưới $10^{-12}$ hiệu điện thế. Phương pháp Jacobi sẽ cần cỡ 700000 lượt.

## Kết quả

@tbl:bnd-tray cho điện trường ở mặt trước lon để trần và ở bên sườn lon quấn băng dính, theo đơn vị điện trường $E_0 = V_0/L$ của khay khi không có lon. Một phương pháp thứ hai kiểm tra lưới: một chuỗi các nghiệm tách biến của @sec:bnd-cylinders, $s^k\cos k\phi$ và $s^{-k}\cos k\phi$ với $k$ lẻ tới 81, được khớp với các lá nhôm và các thành khay. Tại năm điểm trước lon để trần, nơi một cặp mũi dò cách nhau \qty{5}{mm} sẽ đo điện trường, lưới với $h = \qty{1}{mm}$ và chuỗi khớp nhau tới 0,01 %. Với $h = \qty{0.5}{mm}$ chúng khớp nhau tốt hơn 0,005 %. Theo tính duy nhất, mỗi cách đều cho đúng đáp số, trong phạm vi độ chính xác của nó.

| lon đứng ở đâu | lon để trần, mặt trước | lon quấn băng dính, bên sườn |
| --- | --- | --- |
| nước trải rộng | 2 | 2 |
| chỉ có hai thành bên | 1,910 ($-4{,}5$ %) | 2,105 ($+5{,}3$ %) |
| chỉ có hai lá nhôm | 2,071 ($+3{,}6$ %) | 1,936 ($-3{,}2$ %) |
| khay thật, có cả hai | 2,064 ($+3{,}2$ %) | 1,946 ($-2{,}7$ %) |

: Điện trường ở mặt một lon \qty{73}{mm}, theo đơn vị $E_0$: ở mặt trước lon để trần và ở bên sườn lon quấn băng dính, trong nước trải rộng, chỉ giữa hai thành bên (một rãnh dài vô hạn rộng \qty{30}{cm}), chỉ giữa hai lá nhôm (một dải rộng vô hạn dài \qty{36}{cm}), và trong khay có cả hai. {#tbl:bnd-tray}

Hai ảnh hưởng này không cộng lại với nhau. Với lon để trần, riêng hai thành bên làm điện trường giảm 4,5 %, riêng hai lá nhôm làm nó tăng 3,6 %, nên một phép cộng sẽ cho $-0{,}9$ %. Khay thật cho $+3{,}2$ %, gần với trường hợp chỉ có hai lá nhôm. Lí do nằm trong bức tranh ảnh điện của @sec:bnd-images. Lá nhôm giữ thế cố định, và giữa hai lá nhôm các ảnh của lon xếp thành một hàng dọc theo điện trường, cách nhau $L$. Trường của một hàng như vậy tắt dần theo chiều ngang khay như $e^{-2\pi|y|/L}$, nên ở thành khay, cách lon \qty{15}{cm}, nhiễu loạn do lon gây ra đã yếu, và hai thành khay chỉ làm kết quả thay đổi $-0{,}4$ %. Khi chỉ có hai thành bên, các ảnh xếp thành một cột vuông góc với điện trường, cách nhau $W$, và không có gì làm yếu ảnh hưởng của chúng.

Kích thước của khay quyết định nó gần giới hạn nào. Một khay rộng \qty{45}{cm} thay vì 30 cho $+3{,}5$ %, và một khay rộng hơn nữa cho $+3{,}6$ %. Một khay dài \qty{90}{cm} cho $-1{,}6$ %, và chỉ một rãnh dài vô hạn mới đạt $-4{,}5$ %. Tính đối ngẫu của @sec:bnd-cylinders nối hai cột của bảng: lon quấn băng dính giữa hai thành cách nhau \qty{30}{cm} có cùng thừa số với lon để trần giữa hai lá nhôm cách nhau \qty{30}{cm}, $+5{,}3$ %. Với bài thực hành, các hiệu chỉnh này nhỏ nhưng không bỏ qua được, cỡ vài phần trăm, và có dấu ngược nhau cho hai lon (@fig:bnd-tray).

::: figure fig:bnd-tray {fig=e4-01-tray width=1}
Khay \qty{36}{cm} nhân \qty{30}{cm} với một lon để trần \qty{73}{mm} ở giữa. (a) Các đường đẳng thế (màu xám) và các đường dòng điện (màu mực) từ thế tính được, với hai lá nhôm ở hai đầu; các đường dòng điện chạy dọc theo hai thành bên. (b) Độ thay đổi của điện trường ở mặt lon so với giá trị $2E_0$ trong nước trải rộng, tính theo phần trăm, cho lon để trần ở mặt trước và lon quấn băng dính ở bên sườn: khi chỉ có hai thành bên, khi chỉ có hai lá nhôm, và trong khay có cả hai. Khay thật gần với trường hợp chỉ có hai lá nhôm.
:::

::: check chk:bnd-relaxation
1. Vì sao mọi nhánh của lưới có cùng một điện trở, dù bước $h$ bằng bao nhiêu?
2. Một nút nằm trên thành bên. Những nút lân cận nào đi vào trung bình của nó, và vì sao?
3. Một lưới có 500 bước theo chiều dài. Cứ mỗi lần sai số chậm nhất giảm còn $1/e$, phương pháp hồi phục quá mức cần cỡ bao nhiêu lượt quét, và phương pháp Jacobi cần bao nhiêu?
4. Hai thành của một khay được dời ra xa nhau hơn. Điện trường ở mặt trước lon để trần tăng hay giảm, và nhiều nhất là cỡ bao nhiêu?
:::
