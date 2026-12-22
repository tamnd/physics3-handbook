---
title: Bài tập
source: content/F3-mathematical-methods-for-physics-i/10-matrices/exercises.md
source_hash: "83be540a"
translator: agent
reviewed_by: ""
---

## Mạch điện như hệ phương trình

::: exercise exr:mtx-two-cells {level=1 kind=computation}
Trong @fig:mtx-exr-two-cells, một nguồn \qty{12.0}{V} và một nguồn \qty{6.0}{V} cấp điện cho các điện trở $R_1 = \qty{2.0}{kΩ}$, $R_2 = \qty{1.0}{kΩ}$ và $R_3 = \qty{4.0}{kΩ}$. Cả hai nguồn đều có cực $+$ ở phía trên. (a) Viết các phương trình mạch vòng cho các dòng điện vòng $I_1$ và $I_2$ theo chiều kim đồng hồ dưới dạng $\mathsf{A}\mathbf{x} = \mathbf{b}$. (b) Giải chúng, và tìm dòng điện trong $R_3$. (c) Dòng điện đi qua nguồn \qty{6.0}{V} theo chiều nào? Nguồn đó đang được nạp hay đang phóng điện?
:::

::: figure fig:mtx-exr-two-cells {fig=f3-10-exr-two-cells width=0.7}
Hai nguồn của @exr:mtx-two-cells, với các dòng điện vòng $I_1$ và $I_2$ theo chiều kim đồng hồ (màu nhấn).
:::

::: exercise exr:mtx-bridge {level=2 kind=computation}
Mạch cầu của @fig:mtx-exr-bridge có các nhánh $R_1 = \qty{1.0}{kΩ}$, $R_2 = \qty{2.0}{kΩ}$, $R_3 = \qty{2.0}{kΩ}$ và $R_4 = \qty{3.0}{kΩ}$, một điện kế $R_\mathrm{g} = \qty{1.0}{kΩ}$ nối từ B tới D, và một nguồn \qty{9.0}{V}. (a) Viết hệ ba phương trình ba ẩn cho các dòng điện vòng theo chiều kim đồng hồ. Kiểm tra rằng ma trận là đối xứng. (b) Giải nó bằng phép khử, và tìm dòng điện trong điện kế. (c) Với giá trị nào của $R_4$ thì điện kế chỉ số không? Kiểm tra giá trị của bạn bằng hệ phương trình.
:::

::: figure fig:mtx-exr-bridge {fig=f3-10-exr-bridge width=0.7}
Mạch cầu của @exr:mtx-bridge. Mạch vòng 1 là tam giác ABD, mạch vòng 2 là tam giác BCD, và mạch vòng 3 đi qua $R_3$, $R_4$ và nguồn. Mỗi dòng điện vòng đi theo chiều kim đồng hồ.
:::

::: exercise exr:mtx-count-loops {level=1 kind=context}
Một mạng điện có $b$ nhánh và $n$ nút, và nó liền một khối. Khi đó nó có $b - n + 1$ mạch vòng độc lập. (a) Đếm các nhánh và các nút của @fig:mtx-opening, coi nguồn là một nhánh, và kiểm tra rằng mạng có 5 mạch vòng. (b) Nếu bạn cho mỗi nhánh một dòng điện riêng, bạn có bao nhiêu ẩn? Các nút cho bao nhiêu phương trình, và các mạch vòng cho bao nhiêu phương trình? (c) Mười hai điện trở tạo thành các cạnh của một hình lập phương, và một nguồn nối hai đỉnh đối diện. Bạn cần bao nhiêu dòng điện vòng?
:::

## Phép khử

::: exercise exr:mtx-eliminate {level=1 kind=computation}
Giải hệ $2x + y - z = 1$, $x + 3y + 2z = 13$, $3x - y + z = 4$ bằng phép khử. Cho các phần tử trụ, tìm định thức từ chúng, và kiểm tra nghiệm bằng cách thế nó trở lại.
:::

::: exercise exr:mtx-pivot {level=2 kind=computation}
Xét hệ $0{,}0001\,x + y = 1$, $x + y = 2$. (a) Tìm nghiệm đúng của nó tới năm chữ số. (b) Khử mà không đổi chỗ, và làm tròn mỗi kết quả tới ba chữ số có nghĩa. Bạn nhận được nghiệm nào? (c) Đổi chỗ hai phương trình trước, rồi làm như vậy. Giải thích sự khác nhau.
:::

::: exercise exr:mtx-planes {level=2 kind=computation}
Mỗi phương trình ba ẩn là một mặt phẳng, như trong @fig:mtx-exr-planes. Với mỗi hệ, hãy khử, nói xem các mặt phẳng gặp nhau tại một điểm, dọc theo một đường thẳng hay không gặp nhau, và cho mọi nghiệm. (a) $x + y + z = 3$, $x - y + z = 1$, $x + y - z = 1$. (b) $x + y + z = 3$, $x - y + z = 1$, $2x + 2z = 4$. (c) Giống như (b), nhưng với $2x + 2z = 5$.
:::

::: figure fig:mtx-exr-planes {fig=f3-10-exr-planes width=0.7}
Ba mặt phẳng cùng đi qua một đường thẳng, như trong phần (b) của @exr:mtx-planes. Đường thẳng chung vẽ bằng màu nhấn.
:::

## Ma trận như những ánh xạ

::: exercise exr:mtx-rotate {level=1 kind=computation}
(a) Quay vectơ $(2, 1)$ một góc $90^\circ$ và một góc $45^\circ$ ngược chiều kim đồng hồ, và kiểm tra các độ dài. (b) Ma trận có các hàng $(0{,}8; -0{,}6)$ và $(0{,}6; 0{,}8)$ là một ma trận quay. Tìm góc của nó. (c) Chứng minh rằng $\mathsf{R}(\theta)\,\mathsf{R}(-\theta) = \mathsf{I}$.
:::

::: exercise exr:mtx-order {level=1 kind=computation}
Lấy $\mathsf{R}$ và $\mathsf{S}$ của @eq:mtx-order. (a) Tính $\mathsf{S}\mathsf{R}$ và $\mathsf{R}\mathsf{S}$ theo @eq:mtx-product. (b) Cán cờ trong @fig:mtx-predict đi từ $(0, 0)$ tới $(0, 2)$. Tìm ảnh của đầu trên của nó qua mỗi tích, và độ dài của cán cờ trong (b) và trong (c) của hình. (c) Tìm một phép kéo giãn $\mathsf{S}'$ khác $\mathsf{I}$ với $\mathsf{S}'\mathsf{R} = \mathsf{R}\mathsf{S}'$.
:::

::: exercise exr:mtx-tilted-axes {level=2 kind=computation}
Một cái hộp \qty{5.0}{kg} nằm trên một mặt dốc nghiêng $25^\circ$, như trong @fig:mtx-exr-tilted-axes. Trục $x'$ hướng lên theo mặt dốc và trục $y'$ hướng ra khỏi mặt dốc, nên các trục mới là các trục cũ quay đi $25^\circ$. (a) Viết trọng lực $(0, -mg)$ theo các trục cũ, với $g = \const{g}$. (b) Tìm các thành phần của trọng lực theo $x'$ và $y'$ bằng cách lấy $\mathsf{R}(25^\circ)^\mathsf{T}$ nhân với vectơ trọng lực. (c) Kiểm tra rằng độ lớn của trọng lực là như nhau trong cả hai hệ trục.
:::

::: figure fig:mtx-exr-tilted-axes {fig=f3-10-exr-tilted-axes width=0.7}
Cái hộp trên mặt dốc của @exr:mtx-tilted-axes, với các trục $x$, $y$ và các trục đã quay $x'$, $y'$ (màu nhấn), và trọng lực của hộp.
:::

## Định thức

::: exercise exr:mtx-det3 {level=1 kind=computation}
Tìm định thức của ma trận có các hàng $(2, 1, 0)$, $(1, 3, 1)$ và $(0, 1, 2)$. (a) Khai triển theo hàng thứ nhất bằng @eq:mtx-det3. (b) Khử, và nhân các phần tử trụ. (c) Thể tích của hình hộp xiên dựng trên ba cột là bao nhiêu?
:::

::: exercise exr:mtx-shear-reflect {level=2 kind=computation}
@fig:mtx-exr-shear-reflect cho thấy hình vuông đơn vị và ảnh của nó qua ba ánh xạ. (a) Từ ảnh của $\mathbf{e}_1$ và $\mathbf{e}_2$, viết ma trận của mỗi ánh xạ. (b) Tìm định thức của mỗi ma trận, và nói ánh xạ nào có ánh xạ ngược. Tìm các ma trận nghịch đảo. (c) Tìm định thức của phép trượt rồi đến phép đối xứng gương, theo @eq:mtx-det-product, và kiểm tra nó bằng ma trận tích.
:::

::: figure fig:mtx-exr-shear-reflect {fig=f3-10-exr-shear-reflect width=1}
Hình vuông đơn vị (màu xám) và ảnh của nó (màu nhấn) qua ba ánh xạ của @exr:mtx-shear-reflect. (a) Một phép trượt. (b) Một phép đối xứng gương. (c) Một ánh xạ làm dẹt hình vuông.
:::

::: exercise exr:mtx-cramer {level=1 kind=computation}
(a) Giải $3x + 2y = 7$, $x - y = -1$ bằng quy tắc Cramer. (b) Trong @ex:mtx-two-loop, giữ nguyên nguồn \qty{9.0}{V} và cho suất điện động $\mathcal{E}_2$ của nguồn thứ hai thay đổi. Dùng quy tắc Cramer để viết $I_2$ dưới dạng một hàm của $\mathcal{E}_2$. Với $\mathcal{E}_2$ nào thì không có dòng điện trong $R_2$? (c) Giải thích đáp số của (b) từ hiệu điện thế giữa hai đầu $R_3$.
:::

## Kết cấu, khớp dữ liệu và máy tính

::: exercise exr:mtx-bracket {level=2 kind=computation}
Một giá đỡ kệ có hai thanh, như trong @fig:mtx-exr-bracket. Thanh BC nằm ngang và dài \qty{1.2}{m}, và thanh AC đi tới tường tại A, cao hơn B \qty{0.80}{m}. Một tải \qty{2.0}{kN} treo tại C. (a) Viết phương trình cân bằng lực tại C dưới dạng một hệ hai phương trình hai ẩn $T_\mathrm{AC}$ và $T_\mathrm{BC}$, và giải nó. (b) Thanh nào chịu lực căng? (c) Gọi độ cao của A là $h$. Tìm định thức của hệ dưới dạng một hàm của $h$, và nói điều gì xảy ra với các lực khi $h$ tiến tới không.
:::

::: figure fig:mtx-exr-bracket {fig=f3-10-exr-bracket width=0.6}
Giá đỡ kệ của @exr:mtx-bracket: các thanh AC và BC, gắn vào tường bằng gối cố định tại A và B, với một tải tại C.
:::

::: exercise exr:mtx-co2-quadratic {level=3 kind=data}
Khớp parabol $y = a + bx + cx^2$ với các giá trị trung bình hằng năm của `mauna-loa-co2` từ 1990 tới 2020, với $x$ là số năm sau 2005. (a) Viết hệ phương trình chuẩn gồm ba phương trình $\mathsf{X}^\mathsf{T}\mathsf{X}\,\mathbf{p} = \mathsf{X}^\mathsf{T}\mathbf{y}$, với các hàng $(1, x_i, x_i^2)$ trong $\mathsf{X}$. Những phần tử nào bằng không, và vì sao? (b) Giải hệ, và vẽ đồ thị các phần dư. So sánh độ phân tán của chúng với độ phân tán của đường thẳng trong @ex:mtx-co2. (c) Tìm tốc độ tăng vào năm 1990 và năm 2020 từ đạo hàm $b + 2cx$. (d) Dự đoán giá trị của năm 2025 và so sánh nó với tập dữ liệu.
:::

::: exercise exr:mtx-go-solver {level=2 kind=computation}
Viết một chương trình Go giải hệ @eq:mtx-opening-system của phần mở đầu. Dùng hàm `Solve` của ví dụ `loopcurrents`, hoặc gói `mat` của Gonum. (a) In ra các dòng điện vòng và phần dư của mỗi hàng. (b) Đổi $R_8$ từ \qty{6.8}{kΩ} thành \qty{1.0}{kΩ}, dựng lại ma trận theo các quy tắc của @sec:mtx-circuits, và tìm dòng điện mới trong $R_8$. (c) Điền các số ngẫu nhiên vào một ma trận cỡ $n$, và cộng $n$ vào mỗi phần tử trên đường chéo. Đo thời gian giải với $n = 200$, 400 và 800. Thời gian có tăng theo $n^3$ không?
:::

## Khi một hệ phương trình nhạy cảm

::: exercise exr:mtx-near-parallel {level=2 kind=derivation}
Xét hệ $x + y = 2$, $x + (1 + \varepsilon)\,y = 2 + \varepsilon$, với $\varepsilon$ nhỏ và khác không. (a) Chứng minh rằng nghiệm của nó là $(1, 1)$ với mọi $\varepsilon$, và tìm định thức của nó. (b) Cộng $\delta$ vào vế phải của phương trình thứ hai. Chứng minh rằng $y$ trở thành $1 + \delta/\varepsilon$. (c) Với $\varepsilon = 0{,}001$, thay đổi $\delta$ nào dời $y$ đi 1? Thay đổi đó bằng bao nhiêu phần trăm của vế phải?
:::

::: exercise exr:mtx-centring {level=2 kind=data}
(a) Chứng minh rằng nếu các $x_i$ được đo từ giá trị trung bình của chúng, sao cho $\sum x_i = 0$, thì hệ phương trình chuẩn @eq:mtx-normal cho $a = \bar{y}$, giá trị trung bình của các $y_i$, và $b = \sum x_i y_i / \sum x_i^2$. (b) Làm lại phép khớp của @ex:mtx-co2 với $x$ là số năm sau 2005. Dùng $\sum x_i y_i = 4995{,}74$ và $\sum x_i^2 = 2480$, và so sánh với @ex:mtx-co2. (c) Tìm số điều kiện của mỗi ma trận trong hai ma trận của hệ phương trình chuẩn.
:::

## Bài thực hành với mạng điện

::: exercise exr:mtx-lab-analysis {level=2 kind=data}
Dùng các số đọc của bảng trong @lab:mtx-network. (a) Tìm dòng điện $V/R$ trong mỗi điện trở. (b) Lập ma trận của @eq:mtx-opening-system với các điện trở đo được, và giải nó với \qty{9.42}{V} đo được của cục pin. Tìm dòng điện trong mỗi điện trở và so sánh nó với (a). (c) Kiểm tra quy tắc vòng quanh mỗi mạch vòng trong năm mạch vòng với các hiệu điện thế đo được, và quy tắc nút ở tâm. Bạn sẽ đo lại số đọc nào?
:::

::: exercise exr:mtx-lab-tolerance {level=2 kind=computation}
Trong mạng điện của @fig:mtx-opening, với các giá trị ghi và \qty{9.0}{V}, dòng điện trong $R_8$ là \qty{0.188}{mA}. (a) Tăng $R_3$ thêm 1 phần trăm, giải lại, và tìm độ thay đổi của dòng điện trong $R_8$ tính bằng phần trăm. Làm tương tự với $R_1$, và cũng tìm độ thay đổi của dòng điện trong $R_1$. (b) Mỗi điện trở có dung sai 5 phần trăm. Đặt mỗi điện trở ở đầu khoảng của nó làm giảm dòng điện trong $R_8$, rồi ở đầu làm tăng dòng điện đó. Tìm hai dòng điện. (c) Vì sao dòng điện trong $R_8$ nhạy hơn nhiều so với dòng điện trong $R_1$?
:::

::: exercise exr:mtx-lab-ammeter {level=2 kind=computation}
Bạn đo dòng điện trong $R_1$ của @lab:mtx-network bằng đồng hồ ở thang đo dòng điện, có điện trở \qty{10}{Ω}. Đồng hồ được mắc nối tiếp với $R_1$. (a) Những phần tử nào của ma trận của @eq:mtx-opening-system thay đổi, và thay đổi bao nhiêu? (b) Với các giá trị ghi và \qty{9.0}{V}, tìm dòng điện trong $R_1$ khi có và khi không có đồng hồ. (c) So sánh độ thay đổi đó với các độ chênh lệch của bài thực hành. Đồng hồ có làm nhiễu phép đo không?
:::
