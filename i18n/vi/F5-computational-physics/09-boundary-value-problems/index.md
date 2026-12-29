---
title: Bài toán giá trị biên và bài toán giá trị riêng
source: content/F5-computational-physics/09-boundary-value-problems/index.md
source_hash: "816c727d"
translator: agent
reviewed_by: ""
---

::: figure fig:bvp-opening {fig=f5-09-opening width=1}
Một electron trong giếng lượng tử In$_{0{,}16}$Ga$_{0{,}84}$N rộng 3 nm, nằm giữa các lớp GaN. Giếng mô hình sâu 0,5 eV, và khối lượng hiệu dụng là 0,18 $m_\mathrm{e}$. Các mức năng lượng được tính trên một lưới 3999 điểm từ $-10$ đến 10 nm. (a) Thế năng trong điện trường 1,2 MV/cm, làm đáy giếng nghiêng đi 0,36 eV. Hai mức liên kết nằm ở $-0{,}406$ và $-0{,}095$ eV. Mỗi hàm sóng được vẽ quanh mức của chính nó, theo đơn vị tuỳ ý. (b) Hai mức theo điện trường, từ 0 đến 2 MV/cm. Mức dưới giảm từ $-0{,}390$ xuống $-0{,}433$ eV, còn mức trên tăng từ $-0{,}105$ lên $-0{,}082$ eV.
:::

Một điốt phát quang (LED) màu xanh lam tạo ra ánh sáng trong một lớp chỉ dày vài nanômét. Năm 1995, Shuji Nakamura và nhóm của ông ở Nichia mô tả các LED xanh lam và tím được xây quanh một lớp InGaN mỏng duy nhất [@nakamura1995]. InGaN là hợp kim của indi nitrua và gali nitrua, và lớp này nằm giữa những lớp nitrua khác dày hơn. LED xanh lam cho 4,8 mW ánh sáng ở 450 nm với dòng điện 20 mA. Ngày nay, những LED như thế, đặt sau một lớp bột huỳnh quang màu vàng, tạo ra ánh sáng của phần lớn các đèn LED trắng.

Lớp mỏng ấy là một giếng lượng tử. Một electron đi trong tinh thể có năng lượng trong InGaN thấp hơn trong GaN bao quanh, nên lớp này giữ nó lại. Một lỗ trống, tức chỗ trống mà một electron để lại, cũng bị giữ ở đó. Khi một electron rơi vào một lỗ trống, photon mang năng lượng bằng độ rộng vùng cấm của lớp cộng với các mức của electron và lỗ trống trong giếng của chúng. Vì vậy các mức góp phần quyết định màu của đèn.

Với một giếng vuông, Chương 3 đã tìm các mức từ điều kiện khớp @eq:rts-well. Nhưng lớp của một LED không vuông. InGaN không khớp với lớp GaN bên dưới: các nguyên tử của nó cách nhau xa hơn khoảng 2 phần trăm, nên lớp này lớn lên trong trạng thái bị nén. Một tinh thể nitrua bị nén thì tích điện trên hai mặt của nó, và một điện trường mạnh chạy ngang qua lớp. Takeuchi và các cộng sự đã đo được khoảng 1,2 MV/cm trong các giếng In$_{0{,}16}$Ga$_{0{,}84}$N [@takeuchi1998]. Trên 3 nm, điện trường ấy nâng thế năng của một electron thêm 0,36 eV từ bên này sang bên kia của giếng. Mô hình của chương này chỉ đặt điện trường bên trong lớp: đáy giếng nghiêng quanh điểm giữa của nó ở $-0{,}5$ eV, còn GaN ở hai bên vẫn phẳng ở 0. Hình (a) của @fig:bvp-opening vẽ giếng nghiêng này.

Bên trong một giếng nghiêng, hàm sóng không còn là một hàm sin. Điều kiện khớp trở thành một phương trình chứa các hàm đặc biệt, và một thay đổi nhỏ của hình dạng, chẳng hạn một bờ giếng thoải dần hay một lớp thứ hai, làm mất cả phương trình ấy. Máy tính không cần công thức. Nó có thể tự giải phương trình Schrödinger,
$$ -\frac{\hbar^2}{2m}\,\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + V(x)\,\psi = E\,\psi , $$ {#eq:bvp-schrodinger}
với $\psi$ giảm về không ở xa giếng. Ở đây $\psi$ là hàm sóng, $V$ là thế năng và $E$ là năng lượng. Các thông số vùng năng lượng do Vurgaftman và Meyer tập hợp cho hợp kim này độ sâu gần 0,5 eV và khối lượng hiệu dụng gần 0,18 $m_\mathrm{e}$ [@vurgaftman2003]. Với các số đó, chương trình của chương này tìm được hai mức liên kết, ở $-0{,}390$ và $-0{,}105$ eV khi không có điện trường. Trong điện trường 1,2 MV/cm, mức dưới giảm đi 17 meV, như hình (b) cho thấy. Điện trường đẩy electron về phía thấp của giếng, và đẩy lỗ trống về phía ngược lại. Vì vậy ánh sáng dịch về phía đỏ. Riêng phần của electron sẽ làm ánh sáng 450 nm dịch khoảng 3 nm. Nhóm của Takeuchi tìm ra điện trường bằng cách chống lại nó. Một điện áp ngược đặt lên điốt triệt tiêu một phần điện trường trong lớp, ánh sáng dịch ngược về phía xanh, và độ dịch theo điện áp cho biết điện trường.

Phương trình Schrödinger không phải là một bài toán giá trị ban đầu như các bài toán của Chương 6. Không ai cho trước $\psi$ và hệ số góc của nó tại một điểm. Thay vào đó, bài toán cho một điều kiện ở mỗi đầu, và một con số, năng lượng, phải được tìm cùng với nghiệm. Vậy chương này hỏi: các mức năng lượng của một electron trong một giếng không có công thức là bao nhiêu?

@sec:bvp-shooting ngắm một nghiệm từ một đầu rồi chỉnh hướng ngắm cho đến khi nó trúng đầu kia, trước hết cho một sợi cáp treo giữa hai cột, sau đó cho năng lượng của một hộp và của một giếng điều hoà. @sec:bvp-differences viết phương trình trên một lưới thành một hệ tuyến tính ba đường chéo, cho một cánh tản nhiệt dạng thanh, và đo xem sai số giảm theo bước như thế nào. @sec:bvp-eigen biến phương trình Schrödinger thành bài toán giá trị riêng của một ma trận ba đường chéo, tìm các giá trị riêng của nó bằng cách đếm, và tính các mức của @fig:bvp-opening. @sec:bvp-wells thử chương trình trên ba giếng, một giếng vuông, một giếng điều hoà và một giếng bậc bốn, và rút ra từ chúng cách sai số phụ thuộc vào hàm sóng và vào một bước nhảy của thế. @sec:bvp-beam tìm các âm của một cây thước dao động, một bài toán giá trị riêng bậc bốn, bằng hai phát bắn và một định thức, và @sec:bvp-ruler-lab đo các âm ấy bằng một chiếc điện thoại.

## Mục tiêu

Học xong chương này, bạn có thể:

- phân biệt một bài toán giá trị biên với một bài toán giá trị ban đầu, và một bài toán giá trị riêng với cả hai;
- giải một bài toán giá trị biên bằng phương pháp bắn, với các bước Runge-Kutta và phương pháp dây cung;
- tìm các mức của một giếng bằng cách bắn theo năng lượng, kể cả khi nghiệm tăng không giới hạn;
- viết một bài toán giá trị biên thành một hệ ba đường chéo bằng sai phân trung tâm, với một điểm ảo cho một điều kiện về hệ số góc;
- kiểm tra rằng sai số giảm như $h^2$, và giải thích vì sao một bước quá nhỏ lại làm nó tăng lên;
- biến bài toán giá trị riêng của một phương trình vi phân thành bài toán giá trị riêng của một ma trận ba đường chéo đối xứng;
- nói được những giá trị riêng nào của ma trận là đáng tin, dựa vào số điểm trên một bước sóng;
- đếm số giá trị riêng nhỏ hơn một số cho trước từ dấu của các phần tử trụ, và tìm bất kì giá trị riêng nào trong số đó bằng phương pháp chia đôi;
- giải thích vì sao một bước nhảy của thế làm sai số của lưới chỉ giảm như $h$, và khôi phục bậc $h^2$;
- ước lượng sai số của lưới đối với một mức từ hàm sóng của nó, và loại bỏ phần lớn sai số ấy bằng bước Richardson;
- tìm các mode của một dầm, một bài toán bậc bốn, từ hai phát bắn và một định thức;
- khớp một định luật có một độ lệch chưa biết với các âm đo được, và đọc ra một xu hướng trong các phần dư.

## Bạn đã sẵn sàng chưa?

Chương này dùng phương pháp dây cung của Chương 3 (@sec:rts-secant), sai phân bậc hai của Chương 4 (@sec:drv-differences), phương pháp Runge-Kutta của Chương 6 (@sec:ode-runge-kutta), cùng cách giải hệ ba đường chéo và các giá trị riêng của Chương 8 (@sec:lin-lu, @sec:lin-eigen). Hãy thử trả lời các câu hỏi sau.

::: check chk:bvp-ready
1. Viết $y'' = -y$ thành hai phương trình cấp một.
2. Tìm sai phân bậc hai của $f(x) = x^3$ tại $x = 1$ với bước $h = 0{,}1$. So sánh nó với $f''(1)$.
3. Thực hiện một bước của phương pháp dây cung cho $f(s) = s^2 - 2$ từ $s_0 = 1$ và $s_1 = 2$.
4. Tìm các giá trị riêng của ma trận có các hàng $(2, -1)$ và $(-1, 2)$.
:::

## Dự đoán

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn. (1) Một hộp được đặt trên một lưới 10 điểm, và ma trận cho 10 giá trị riêng. Bao nhiêu giá trị trong số đó nằm trong phạm vi 10 phần trăm quanh các mức thật: cả 10, khoảng 5, hay khoảng 3? (2) Chia đôi bước của lưới. Sai số của mức thấp nhất bị chia cho 2, 4 hay 16? (3) Một phát bắn cho giếng điều hoà tăng tới một triệu ở đầu xa, trừ khi năng lượng đúng. Phương pháp bắn có còn tìm được mức năng lượng đến chín chữ số không? @sec:bvp-shooting và @sec:bvp-eigen sẽ cho câu trả lời, và @exr:bvp-predict-check đề nghị bạn kiểm tra lại dự đoán của mình.
