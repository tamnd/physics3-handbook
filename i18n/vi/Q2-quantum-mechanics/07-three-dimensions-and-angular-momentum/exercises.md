---
title: Bài tập
source: content/Q2-quantum-mechanics/07-three-dimensions-and-angular-momentum/exercises.md
source_hash: "bc063a58"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 chỉ dùng một ý trong một mục, còn bài tập mức 2 kết hợp hai hoặc ba ý. Bài tập mức 3 đòi hỏi bạn tự lập kế hoạch giải. Lời giải nằm ở cuối chương. Các số đếm và danh sách mức trong @exr:agm-which-box là do tính ra, không phải đo được. Các vạch trong @exr:agm-mixed-lines là số liệu đo.

## Những chiếc hộp

::: exercise exr:agm-flat-box (Chiếc hộp dẹt) {level=1 kind=computation}
Một electron ở trong chiếc hộp có đáy vuông $2 \times 2$ nanômét và chiều cao $\qty{1}{nm}$. (a) Viết các mức của nó dưới dạng $\varepsilon\,(n_1^2 + n_2^2 + 4n_3^2)$, và tìm $\varepsilon$ theo electronvôn. (b) Lập danh sách năm mức đầu tiên, kèm các số và độ suy biến. (c) Mức đầu tiên có $n_3 = 2$ mang những số nào, và dưới nó có bao nhiêu mức? (d) Hãy nói bằng lời vì sao một chiếc hộp dẹt hơn nữa lại xử sự như một mặt phẳng không có chiều cao.
:::

::: exercise exr:agm-which-box (Hộp nào đây?) {level=2 kind=data}
@fig:agm-ex-boxes vẽ các mức thấp nhất của một electron trong ba chiếc hộp. Một hộp là hình lập phương. Một hộp có hai cạnh bằng nhau và cạnh thứ ba dài hơn. Hộp thứ ba có hai cạnh bằng nhau và cạnh thứ ba ngắn hơn. (a) Hộp nào là hộp nào? Chỉ dùng độ suy biến của các mức kích thích đầu tiên. (b) Tìm cạnh của hình lập phương. (c) Tìm cả hai loại cạnh của hai hộp kia. (d) Trong hộp nào electron hấp thụ ánh sáng có bước sóng dài nhất, và bước sóng ấy là bao nhiêu?
:::

::: figure fig:agm-ex-boxes {fig=q2-07-ex-boxes width=1}
Ba mức thấp nhất của một electron trong ba chiếc hộp, dùng cho @exr:agm-which-box. Con số ở mỗi mức là năng lượng tính bằng electronvôn, và các vạch ngắn là các trạng thái của mức.
:::

::: exercise exr:agm-layer-count (Đếm trong hai chiều) {level=2 kind=derivation}
Một electron bị nhốt trong hình vuông cạnh $a$. Nó không chuyển động theo $z$. (a) Chứng minh rằng số trạng thái dưới năng lượng $E$ gần bằng $\frac{\pi}{4}R^2$, với $R$ như ở Mục 1. (b) Đếm các chấm đỏ trong @fig:agm-dots (a). Với chúng, $n_1^2 + n_2^2$ không quá 99. So sánh với công thức. (c) Số ấy tăng thế nào theo $E$? Trong ba chiều có gì khác? (d) Một hình vuông có diện tích $\qty{1}{\micro m^2}$ có bao nhiêu trạng thái giữa $E$ và $E + \mathrm{d}E$? Con số ấy có phụ thuộc $E$ không?
:::

::: exercise exr:agm-nitrogen (Không khí trong bình) {level=2 kind=computation}
Một phân tử nitơ, khối lượng $\qty{4.65e-26}{kg}$, bay trong hình lập phương cạnh $\qty{10}{cm}$ ở $\qty{300}{K}$. Năng lượng trung bình của nó là $\frac32 k_\mathrm{B}T$. (a) Tìm $\varepsilon_0$ và $R$. (b) Có bao nhiêu trạng thái nằm dưới năng lượng này? (c) Hình lập phương chứa $2{,}4 \times 10^{22}$ phân tử. Mỗi phân tử có bao nhiêu trạng thái? (d) Ở nhiệt độ nào thì mỗi phân tử chỉ còn một trạng thái? Vì sao không ai thấy điều này với nitơ?
:::

::: exercise exr:agm-spring-ball (Lò xo theo mọi hướng) {level=2 kind=derivation}
Một hạt có thế năng $U = \frac12 m\omega^2(x^2 + y^2 + z^2)$. (a) Chứng minh rằng phương trình tách ra được, như với chiếc hộp, và $E = \hbar\omega\,(n_1 + n_2 + n_3 + \frac32)$. (b) Tìm độ suy biến của bốn mức đầu tiên. (c) Mỗi trạng thái có chỗ cho hai proton, theo quy tắc bạn đã gặp ở benzen. Bao nhiêu proton lấp đầy mức đầu tiên, hai mức đầu, ba mức đầu? (d) Các hạt nhân có 2, 8 và 20 proton đặc biệt bền. Điều này gợi ý gì?
:::

## Các toán tử

::: exercise exr:agm-lz-shapes (Hình nào quay?) {level=1 kind=computation}
Cho $\hat{L}_z$ tác dụng lên các hàm sau của $x$ và $y$. Với hàm nào $L_z$ xác định, và giá trị của nó là bao nhiêu? (a) $x^2 + y^2$. (b) $xy$. (c) $x^2 - y^2$. (d) $(x + iy)^2$. (e) Viết $x^2 - y^2$ thành tổng của hai hàm có $L_z$ xác định. Một phép đo cho những kết quả nào, với xác suất bao nhiêu?
:::

::: exercise exr:agm-vector-rule (Mọi mũi tên đều quay như nhau) {level=2 kind=derivation}
Hãy so @eq:agm-lz-place với $[\hat{L}_z, \hat{L}_x] = i\hbar\,\hat{L}_y$. (a) Viết ra quy tắc tương tự cho động lượng, và kiểm tra một dòng của nó. (b) Chứng minh rằng $\hat{x}^2 + \hat{y}^2$ giao hoán với $\hat{L}_z$. (c) Dùng (a) và (b) để chứng minh rằng $\hat{p}^2$ và $\hat{r}^2$ giao hoán với cả ba thành phần. (d) Chứng minh rằng $\hat{x}\hat{L}_x + \hat{y}\hat{L}_y + \hat{z}\hat{L}_z = 0$. Điều này nói gì về mũi tên $\mathbf{L}$?
:::

::: exercise exr:agm-card (Những phép quay của một tấm thẻ) {level=2 kind=computation}
Bạn quay một tấm thẻ góc $\varepsilon$ quanh $x$ rồi quanh $y$. Một người bạn làm theo thứ tự ngược lại. (a) Hai tấm thẻ lệch nhau góc bao nhiêu khi $\varepsilon = 2°$ và khi $\varepsilon = 5°$? (b) Bạn muốn quay một vệ tinh $1°$ quanh trục $z$. Nhưng các động cơ của nó chỉ quay được $2°$ quanh $x$ và $y$, theo chiều thuận và chiều ngược. Bốn phép quay $+x$, $+y$, $-x$, $-y$ liên tiếp làm nó xoay đi một chút quanh $z$. Bạn cần bao nhiêu lượt như thế? (c) Với những phép quay một phần tư vòng, quy tắc $\varepsilon^2$ cho $141°$. Hãy thử với một quyển sách, hoặc theo dõi ba trục. Phép quay duy nhất nào đưa từ kết quả này đến kết quả kia?
:::

::: exercise exr:agm-two-particles (Hai hạt cùng một lúc) {level=3 kind=derivation}
Hai hạt có mômen động lượng $\hat{\mathbf{L}}_1$ và $\hat{\mathbf{L}}_2$. Các toán tử của những hạt khác nhau giao hoán với nhau. (a) Chứng minh rằng các thành phần của tổng $\hat{\mathbf{J}} = \hat{\mathbf{L}}_1 + \hat{\mathbf{L}}_2$ thoả mãn @eq:agm-algebra. (b) Từ đó suy ra gì về các giá trị có thể có của $J^2$ và $J_z$? (c) Chứng minh rằng hiệu $\hat{\mathbf{L}}_1 - \hat{\mathbf{L}}_2$ không thoả mãn @eq:agm-algebra. (d) Cả hai hạt đều có $l = 1$ và $m_l = 1$. Chứng minh rằng trạng thái này có $J^2$ xác định, và tìm giá trị ấy.
:::

## Cái thang

::: exercise exr:agm-list (Tất cả về $l = 3$) {level=1 kind=computation}
(a) Viết ra các giá trị của $L_z$ với $l = 3$ và độ dài của mũi tên. (b) Tìm góc giữa mũi tên và trục $z$ cho từng $m_l$. (c) Tìm sáu thừa số của $\hat{L}_+$ từ dưới lên trên. Những bước nào lớn nhất? (d) Trong trạng thái nào $\Delta L_x$ lớn nhất?
:::

::: exercise exr:agm-one-half (Cột có một nửa) {level=2 kind=computation}
Lấy $l = \frac12$ với hai trạng thái $m_l = \pm\frac12$. (a) Tìm bảng của $\hat{L}_+$ và $\hat{L}_-$ bằng @eq:agm-roots. (b) Tìm bảng của $\hat{L}_x$, $\hat{L}_y$ và $\hat{L}_z$. (c) So chúng với bảng của các tinh thể trong @ex:cmt-crystals và của $\hat{C}$ trong @eq:cmt-circle. (d) Một phép đo $L_x$ có thể cho những kết quả nào, và với xác suất bao nhiêu trong trạng thái trên? (e) $\Delta L_x\,\Delta L_y$ có đúng bằng giới hạn không?
:::

::: exercise exr:agm-mixed-lines (Ba phân tử trong một đám mây) {level=2 kind=data}
Một kính thiên văn vô tuyến nhìn vào một đám mây. @fig:agm-ex-lines vẽ các vạch của ba phân tử trong khoảng từ 40 đến $\qty{360}{GHz}$. Mỗi phân tử là một cái que thẳng, nên các vạch của nó tuân theo @eq:agm-turning. (a) Hãy chia các vạch thành ba họ. (b) Mức trên của mỗi vạch có $l$ bằng bao nhiêu? (c) Tìm mômen quán tính của mỗi phân tử từ vạch đầu tiên của nó. (d) Ba phân tử là CO, HCN và CS. Họ nào thuộc về phân tử nào? Hãy nghĩ đến khối lượng và chiều dài. (e) Lúc đầu, kính thiên văn mới chỉ tìm thấy một vạch, gần $\qty{345}{GHz}$. Bạn sẽ dò tiếp ở tần số nào để biết chắc đó là phân tử nào?
:::

::: figure fig:agm-ex-lines {fig=q2-07-ex-lines width=1}
Các vạch vô tuyến của ba phân tử [@pickett1998], dùng cho @exr:agm-mixed-lines. Các con số là tần số tính bằng gigahéc.
:::

::: exercise exr:agm-middle-state (Không có gì dọc theo $z$) {level=2 kind=computation}
Một hạt ở trạng thái $\lvert 1, 0\rangle$. (a) Một phép đo $L_x$ có thể cho những kết quả nào, với xác suất bao nhiêu? (b) Tìm $\Delta L_x$ và $\Delta L_y$. So sánh với @eq:agm-spreads. (c) Sau khi phép đo cho $L_x = \hbar$, có người đo $L_z$. Kết quả nào có thể hiện ra? (d) Có trục nào mà dọc theo nó, trạng thái này có một giá trị chắc chắn và khác không không? Hãy nhìn vào giá trị trung bình của cả ba thành phần.
:::

::: exercise exr:agm-any-spread (Độ tản ở mọi bậc) {level=2 kind=derivation}
(a) Chứng minh rằng trong trạng thái $\lvert l, m_l\rangle$, trung bình của $L_x$ và của $L_y$ bằng không. (b) Chứng minh rằng $\Delta L_x = \hbar\sqrt{(l(l + 1) - m_l^2)/2}$. (c) Nó nhỏ nhất với $m_l$ nào, lớn nhất với $m_l$ nào? (d) Với những trạng thái nào, tích của hai độ tản đúng bằng giới hạn? (e) Tỉ số $\Delta L_x/L$ là bao nhiêu khi $m_l = 0$ và $l$ lớn? Hãy so với một bánh xe có trục nằm ngang, theo một hướng không biết trước.
:::

## Các góc

::: exercise exr:agm-ring-functions (Được phép trên cái vòng) {level=1 kind=computation}
Hàm nào sau đây có thể là hàm sóng trên một cái vòng? Với các hàm được phép, hãy nói một phép đo cho những giá trị nào của $L_z$, với xác suất bao nhiêu. (a) $\cos\phi$. (b) $\sin\frac{3\phi}{2}$. (c) $\cos^2\phi$. (d) $e^{2i\phi} + 2e^{-i\phi}$. (e) $\phi\,(2\pi - \phi)$.
:::

::: exercise exr:agm-ring-electrons (Một cái vòng lớn hơn) {level=2 kind=data}
@fig:agm-ex-ring nói về những cái vòng có $N$ nguyên tử cacbon và $N$ electron. Hình (a) vẽ các mức theo đơn vị $\hbar^2/(2mR^2)$. Hình (b) vẽ bước sóng của bước nhảy đầu tiên trong mô hình này. Khoảng cách giữa hai nguyên tử cạnh nhau dọc theo vòng luôn là $\qty{0.140}{nm}$. (a) Chứng minh rằng các vòng có mức trên cùng đầy là $N = 2, 6, 10, 14, 18$. (b) Chứng minh rằng với các vòng ấy, bước nhảy đầu tiên cần năng lượng $\frac{N}{2}\hbar^2/(2mR^2)$. (c) Đọc bước sóng của $N = 10$ và 18 từ hình, rồi kiểm tra bằng công thức. (d) Từ $N$ nào trở đi thì các vòng có màu? (e) Một cái vòng thật có 18 nguyên tử hấp thụ ánh sáng ở $\qty{454}{nm}$, và mạnh hơn mười lần ở $\qty{375}{nm}$ [@lungerich2016]. Mô hình đúng ở điểm nào, sai ở điểm nào?
:::

::: figure fig:agm-ex-ring {fig=q2-07-ex-ring width=1}
Những cái vòng có $N$ electron, dùng cho @exr:agm-ring-electrons. (a) Các mức với 6 và với 10 electron. (b) Bước sóng của bước nhảy đầu tiên theo $N$.
:::

::: exercise exr:agm-test-functions ($l$ bằng bao nhiêu?) {level=1 kind=computation}
Cho toán tử của @eq:agm-square-angles tác dụng lên các hàm sau, và tìm $l$. (a) $\cos\theta$. (b) $3\cos^2\theta - 1$. (c) $\cos^2\theta$. Vì sao (c) khác hai hàm kia? Hãy viết nó thành tổng của hai hàm có $L^2$ xác định.
:::

::: exercise exr:agm-l-two (Từ trên cùng của $l = 2$ đi xuống) {level=2 kind=derivation}
(a) Bắt đầu với $\sin^2\theta\,e^{2i\phi}$ và bước xuống hai lần bằng $\hat{L}_-$. (b) Dùng @eq:agm-square-angles để kiểm tra rằng hàm cuối cùng có $l = 2$. (c) Các nút của nó nằm ở những góc $\theta$ nào? (d) Xác suất trên một đơn vị góc khối của trạng thái này lớn nhất ở hai cực. Ở đó nó lớn gấp mấy lần ở xích đạo?
:::

::: exercise exr:agm-square-angles (Bình phương viết theo các góc) {level=3 kind=derivation}
Cho $\psi = \Theta(\theta)\,e^{im_l\phi}$. (a) Chứng minh rằng $\hat{L}_+\psi = \hbar\,\bigl(\Theta' - m_l\cot\theta\,\Theta\bigr)\,e^{i(m_l + 1)\phi}$, trong đó $\cot\theta = \cos\theta/\sin\theta$. (b) Cho $\hat{L}_-$ tác dụng lên kết quả. (c) Cộng thêm $\hat{L}_z^2 + \hbar\hat{L}_z$ và tìm $\hat{L}^2\psi$. (d) Chứng minh rằng đó chính là @eq:agm-square-angles. (e) Bước nào sẽ sai nếu bạn đổi chỗ $\hat{L}_-$ và $\hat{L}_+$ mà giữ nguyên phần còn lại?
:::
