---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/10-matrices/08-mtx-misconceptions.md
source_hash: "ea2f429f"
translator: agent
reviewed_by: ""
---

Sáu ý sai về ma trận và hệ phương trình tuyến tính là phổ biến, kể cả ở những sinh viên giải được các hệ đó. Mỗi ý dưới đây đi kèm với bằng chứng chống lại nó.

::: misconception mis:mtx-commute (Thứ tự của một tích không quan trọng)
Với các số thì $ab = ba$, nhưng với ma trận thì thứ tự là thứ tự của các ánh xạ (@sec:mtx-matrices). Trong @eq:mtx-order, phép quay một phần tư vòng và phép kéo giãn cho $\mathsf{S}\mathsf{R}$ có hàng đầu $(0, -2)$ và $\mathsf{R}\mathsf{S}$ có hàng đầu $(0, -1)$. Hai lá cờ của @fig:mtx-predict khác nhau: một cán cờ dài 4, cán kia dài 2. Trong không gian, hai phép quay quanh hai trục khác nhau cũng cho các kết quả khác nhau (@fig:mtx-rotation-cube). Thứ tự chỉ không quan trọng trong những trường hợp đặc biệt, như hai phép quay quanh cùng một trục.
:::

::: misconception mis:mtx-loop-current (Một dòng điện vòng là dòng điện trong một điện trở)
Một dòng điện vòng là dòng điện trong một điện trở chỉ khi điện trở đó nằm trong một mạch vòng duy nhất. Một điện trở mà hai mạch vòng dùng chung mang hiệu của hai dòng điện vòng của chúng (@sec:mtx-circuits). Trong phần mở đầu, $I_3 = \qty{4.41}{mA}$ và $I_4 = \qty{4.59}{mA}$, nhưng $R_8$ dùng chung chỉ mang \qty{0.19}{mA}. Bài thực hành đọc được \qty{0.217}{mA} trong $R_8$, còn hệ với các giá trị đo được cho \qty{0.218}{mA} (@lab:mtx-network). Một hiệu âm không phải là một lỗi. Nó cho biết dòng điện chạy ngược chiều mũi tên của mạch vòng thứ nhất.
:::

::: misconception mis:mtx-small-det (Một định thức nhỏ nghĩa là một hệ nhạy cảm)
Định thức đo kích thước của một ánh xạ, còn số điều kiện đo hình dạng của nó (@sec:mtx-ill-conditioned). Ma trận $0{,}1\,\mathsf{I}$ có định thức 0,01, như ma trận của @eq:mtx-near-parallel. Nhưng $0{,}1\,\mathsf{I}$ chỉ thu nhỏ mỗi vectơ đi 10 lần, nên số điều kiện của nó bằng 1, và một sai số 1 phần trăm trong dữ liệu cho một sai số 1 phần trăm trong nghiệm. Ma trận gần song song có $\kappa = 402$ (@fig:mtx-misc-det). Với 10 ẩn, $0{,}1\,\mathsf{I}$ có định thức $10^{-10}$ và vẫn an toàn như $\mathsf{I}$.
:::

::: figure fig:mtx-misc-det {fig=f3-10-misc-det width=1}
Hai ánh xạ có cùng định thức 0,01, vẽ trên cùng một thang trên hình vuông đơn vị (màu xám). (a) Ánh xạ $0{,}1\,\mathsf{I}$ cho một hình vuông nhỏ, và $\kappa = 1$. (b) Ma trận của @eq:mtx-near-parallel cho một hình bình hành mảnh đến mức trông như một đường thẳng, và $\kappa = 402$.
:::

::: misconception mis:mtx-small-residual (Một phần dư nhỏ chứng tỏ một nghiệm tốt)
Phần dư cho biết một nghiệm khớp với các phương trình tốt đến đâu, chứ không cho biết nó gần nghiệm đúng đến đâu (@sec:mtx-ill-conditioned). Với @eq:mtx-near-parallel, lấy nghiệm sai $x = 2$, $y = 0$. Phần dư của nó là $(0; 0{,}01)$, một độ lệch bằng 0,5 phần trăm của dữ liệu, nhưng nghiệm đúng là $(1, 1)$. Mỗi ẩn sai 1, một sai số 100 phần trăm. Với một hệ có điều kiện xấu, hãy thay đổi dữ liệu theo sai số của chúng và xem nghiệm dịch đi bao xa.
:::

::: misconception mis:mtx-too-many (Nhiều phương trình hơn số ẩn thì không có nghiệm)
Một hệ có nhiều phương trình hơn số ẩn nói chung không có nghiệm đúng, nhưng nó có một nghiệm tốt nhất. Ba mươi mốt năm số liệu cacbon điôxit của @ex:mtx-co2 cho 31 phương trình với hai ẩn, tung độ gốc và hệ số góc. Không có đường thẳng nào đi qua cả 31 điểm. Các phương trình chuẩn @eq:mtx-normal của @sec:mtx-structures cho đường thẳng bình phương tối thiểu, với hệ số góc \qty{2.01}{µmol/mol} mỗi năm. Nhiều dữ liệu hơn số ẩn là trường hợp thông thường của một phép đo, và nó cho bạn thấy độ tản mát.
:::

::: misconception mis:mtx-inverse (Giải một hệ bằng cách tính ma trận nghịch đảo)
Nghiệm là $\mathbf{x} = \mathsf{A}^{-1}\mathbf{b}$, nhưng bạn không cần $\mathsf{A}^{-1}$ để tìm nó. Phép khử cần khoảng $n^3/3$ phép nhân (@sec:mtx-elimination), còn ma trận nghịch đảo cần khoảng $n^3$, gấp ba lần. Ma trận nghịch đảo cũng thêm sai số làm tròn, và nó làm mất các số không của một ma trận thưa như hình thang của @fig:mtx-three-loop. Một chương trình giải hệ bằng phép khử. Chỉ tính ma trận nghịch đảo khi bạn cần các phần tử của nó.
:::
