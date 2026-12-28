---
title: Bài tập
source: content/Q2-quantum-mechanics/05-the-formalism/exercises.md
source_hash: "3ccdfc63"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 chỉ dùng một ý trong một mục, còn bài tập mức 2 kết hợp hai hoặc ba ý. Bài tập mức 3 đòi hỏi bạn tự lập kế hoạch giải. Lời giải nằm ở cuối chương. Các tấm phim là lí tưởng, trừ khi đề bài nói khác. Mọi số đếm đều được mô phỏng.

## Dãy phim

::: exercise exr:brk-stack (Hai tấm phim ở giữa) {level=1 kind=computation}
@fig:brk-ex-films cho thấy một dãy bốn tấm phim, nhìn dọc theo chùm sáng. (a) Bao nhiêu phần ánh sáng sau tấm thứ nhất đi qua được từng tấm tiếp theo? (b) Bao nhiêu phần đi qua cả dãy? (c) So sánh với ba tấm phim ở $0°$, $45°$ và $90°$. (d) Ánh sáng trước tấm thứ nhất đến từ một ngọn đèn. Bao nhiêu phần của nó tới được cuối dãy? (e) Bỏ tấm thứ hai ra. Bây giờ bao nhiêu phần đi qua?
:::

::: figure fig:brk-ex-films {fig=q2-05-ex-films width=0.9}
Một dãy bốn tấm phim, dùng cho @exr:brk-stack. Các góc là góc của các trục.
:::

::: exercise exr:brk-counts (Tìm hướng) {level=2 kind=data}
Một nguồn gửi 1000 photon có cùng một hướng chưa biết tới một tấm phim, ở mỗi góc trong 12 góc của tấm phim. @fig:brk-ex-counts cho thấy số tiếng tách. Đôi khi máy dò cũng kêu dù không có photon nào đến. (a) Số đếm lớn nhất ở đâu và nhỏ nhất ở đâu? Hãy tìm hướng của các photon. (b) Bao nhiêu tiếng tách do chính máy dò gây ra? (c) Bạn chờ đợi số đếm nào ở $60°$? (d) Độ tản mạn của nó lớn bao nhiêu, và điểm đo có phù hợp không? (e) Tấm phim không phân biệt được hướng $\alpha$ với một hướng khác. Đó là hướng nào, và vì sao điều ấy không quan trọng?
:::

::: figure fig:brk-ex-counts {fig=q2-05-ex-counts width=0.85}
Số tiếng tách sau một tấm phim, với 1000 photon ở mỗi góc, dùng cho @exr:brk-counts.
:::

::: exercise exr:brk-real-films (Những tấm phim lấy bớt nhiều hơn) {level=2 kind=computation}
Một tấm phim thật chỉ cho qua 80 % ánh sáng dao động dọc theo trục của nó. Với ánh sáng dao động vuông góc với trục, nó không cho gì qua. Sau tấm thứ nhất, $N$ tấm phim nữa dẫn ánh sáng tới $90°$ bằng $N$ bước bằng nhau. (a) Viết ra phần ánh sáng đi qua được. (b) Tính nó với $N = 1$ đến 6. $N$ nào tốt nhất? (c) Với $N$ ấy, phim lí tưởng tốt hơn bao nhiêu lần? (d) Điều gì xảy ra khi $N$ tăng mãi, với phim thật và với phim lí tưởng?
:::

::: exercise exr:brk-best-row (Những góc tốt nhất) {level=3 kind=derivation}
Bạn có $N$ tấm phim sau tấm thứ nhất, và tấm cuối phải đứng ở $90°$. Góc của các tấm khác do bạn chọn. (a) Hãy chứng minh rằng hai bước liền nhau $x$ và $y$ có tổng không đổi thì cho qua nhiều ánh sáng nhất khi chúng bằng nhau. (b) Từ đó suy ra điều gì về dãy tốt nhất? (c) Hãy chứng minh rằng khi $N$ lớn, phần bị mất vào khoảng $\pi^2/(4N)$. (d) Cần bao nhiêu tấm phim để chỉ mất 1 %?
:::

## Ket và thành phần

::: exercise exr:brk-components (Một photon khác, hai danh sách) {level=1 kind=computation}
Một photon có các thành phần $(0{,}8;\ -0{,}6)$. (a) Kiểm tra rằng độ dài bằng 1. (b) Nó có hướng nào, và tấm phim nào chắc chắn cho nó qua? (c) Tìm các thành phần của nó trong cơ sở xoay đi $45°$. (d) Tấm phim ở $45°$ cho xác suất bao nhiêu? Kiểm tra lại bằng định luật Malus.
:::

::: exercise exr:brk-same-state (Có phải là một không?) {level=2 kind=computation}
Năm người bạn mô tả một photon bằng những danh sách sau, tất cả trong cùng một cơ sở:
$$ \tfrac{1}{\sqrt2}(1, i) , \quad \tfrac{1}{\sqrt2}(i, -1) , \quad \tfrac{1}{\sqrt2}(1, -i) , \quad \tfrac{1}{\sqrt2}(-i, 1) , \quad \tfrac12(1 + i, -1 + i) . $$
(a) Những danh sách nào chỉ cùng một trạng thái? (b) Vẽ hai kim của danh sách đầu và danh sách cuối. (c) Nhìn vào các kim, làm sao thấy được hai danh sách thuộc về cùng một trạng thái? (d) Tìm một tấm phim hoặc một phép thử khác phân biệt được những trạng thái khác nhau.
:::

::: exercise exr:brk-list (Một danh sách năng lượng) {level=2 kind=data}
@fig:brk-ex-list cho thấy các biên độ của một electron trong hộp ứng với các mức của hộp. (a) Độ dài của trạng thái này có bằng 1 không? (b) Người ta đo năng lượng. Có thể được những kết quả nào, và mỗi kết quả xuất hiện thường xuyên đến đâu? (c) Tìm năng lượng trung bình theo đơn vị $E_1$. (d) Ở chính giữa hộp, $\psi_1 = \sqrt{2/a}$ và $\psi_3 = -\sqrt{2/a}$. Mật độ ở đó bằng bao nhiêu? (e) Một người bạn quên dấu của biên độ thứ hai. Bây giờ mật độ ở giữa bằng bao nhiêu? Năng lượng trung bình có thay đổi không?
:::

::: figure fig:brk-ex-list {fig=q2-05-ex-list width=0.75}
Các biên độ của một trạng thái ứng với các mức của hộp, dùng cho @exr:brk-list.
:::

## Tích trong

::: exercise exr:brk-bra (Tính tích trong bằng tay) {level=1 kind=computation}
Một photon có các thành phần $(1 + 2i, 2)$ nhân với một số thực dương $N$. (a) Tìm $N$. (b) Viết ra bra của nó. (c) Tìm tích trong của nó với $\lvert\mathrm{C}_+\rangle$ và với $\lvert\mathrm{C}_-\rangle$. (d) Tìm hai xác suất. Vì sao tổng của chúng phải bằng 1?
:::

::: exercise exr:brk-elliptic (Không thẳng mà cũng không tròn) {level=2 kind=derivation}
Một photon ở trạng thái có các thành phần $(0{,}8;\ 0{,}6i)$. (a) Hãy chứng minh rằng nó đi qua tấm phim ở góc $\theta$ với xác suất $\frac12 + 0{,}14\cos 2\theta$. (b) Xác suất này thay đổi giữa những giá trị nào? Có tấm phim nào chắc chắn chặn được nó không? (c) Một nguồn khác gửi đi 64 % số photon ở trạng thái $\lvert\mathrm{H}\rangle$ và 36 % ở trạng thái $\lvert\mathrm{V}\rangle$. Tấm phim nói gì về chúng? (d) Tìm một phép thử phân biệt được hai nguồn, và tính xem nó cho kết quả gì với mỗi nguồn.
:::

::: exercise exr:brk-three-cells (Vị trí có ba giá trị) {level=2 kind=computation}
Một hạt nằm ở một trong ba ô. Hãy xét ba trạng thái có các thành phần
$$ \tfrac{1}{\sqrt3}(1, 1, 1) , \qquad \tfrac{1}{\sqrt2}(1, 0, -1) , \qquad \tfrac{1}{\sqrt6}(1, -2, 1) . $$
(a) Hãy chứng minh chúng là một cơ sở: mỗi trạng thái có độ dài 1, và hai trạng thái bất kì trực giao với nhau. (b) Hạt chắc chắn ở trong ô thứ nhất. Tìm các thành phần của nó trong cơ sở mới. (c) Cộng các bình phương lại. (d) Bây giờ hạt ở trạng thái thứ ba của cơ sở mới. Có thể tìm thấy nó ở đâu, và với xác suất bao nhiêu? (e) Trạng thái nào trong ba trạng thái này giống ba trạng thái đầu tiên của hộp, và vì sao?
:::

::: exercise exr:brk-unknown (Một trạng thái chưa biết) {level=3 kind=data}
Nhiều photon đến trong cùng một trạng thái chưa biết $(a, b\,e^{i\delta})$, với $a$ và $b$ là số thực không âm. Tấm phim ở $0°$ cho qua 36 % số photon, tấm phim ở $45°$ cho qua 50 %. Một dụng cụ chỉ để $\lvert\mathrm{C}_+\rangle$ đi qua thì cho qua 98 %. (a) Tìm $a$ và $b$. (b) Phép thử thứ hai nói gì về $\delta$? (c) Tìm $\delta$. (d) Một tấm phim thứ ba ở một góc khác có làm thay được phép thử cuối không? (e) Cần bao nhiêu phép thử để biết một trạng thái của photon, và vì sao không thể làm tất cả trên cùng một photon?
:::

## Đại lượng quan sát được

::: exercise exr:brk-mean (Một tinh thể đã xoay) {level=1 kind=computation}
Một tinh thể canxit có vạch ở $45°$. Các photon có hướng $20°$ đi tới. (a) Viết ma trận của tinh thể. (b) Tìm giá trị trung bình nhờ @eq:brk-mean. (c) Tìm hai xác suất từ góc, rồi tính giá trị trung bình từ chúng. (d) Với hướng nào của photon thì giá trị trung bình bằng không?
:::

::: exercise exr:brk-matrix (Các giá trị từ một bảng) {level=2 kind=computation}
Một đại lượng quan sát được có ma trận với các hàng $(2, 1 - i)$ và $(1 + i, 3)$. (a) Hãy chứng tỏ nó là Hermite. (b) Tìm các giá trị riêng của nó. (c) Tìm hai vectơ riêng có độ dài 1, và chứng tỏ chúng trực giao. (d) Trạng thái là $\lvert\mathrm{H}\rangle$. Tìm xác suất của hai giá trị. (e) Tính trung bình từ các xác suất ấy, và tìm nó trong ma trận.
:::

::: exercise exr:brk-ellipse (Đọc ma trận từ một elip) {level=2 kind=data}
@fig:brk-ex-ellipse cho thấy một ma trận Hermite với các số thực biến mọi mũi tên có độ dài 1 thành gì. Hai mũi tên đậm vẫn giữ phương và chiều của chúng. (a) Đọc các giá trị riêng và hướng của các vectơ riêng. (b) Tìm ma trận. Hãy làm như trong @der:brk-crystal, hoặc dựng nó từ @eq:brk-elements. (c) Cộng hai số trên đường chéo. Bạn có nhận ra con số này không? (d) Đại lượng này có giá trị trung bình bao nhiêu với một photon ở trạng thái $\lvert\mathrm{V}\rangle$?
:::

::: figure fig:brk-ex-ellipse {fig=q2-05-ex-ellipse width=0.75}
Đường tròn của mọi mũi tên có độ dài 1 (đứt nét) và cái mà một ma trận biến nó thành (liền), dùng cho @exr:brk-ellipse.
:::

::: exercise exr:brk-not-hermitian (Một bảng nói dối) {level=2 kind=derivation}
Có người mời bạn mua một dụng cụ có ma trận với các hàng $(0, 2)$ và $(\frac12, 0)$. (a) Hãy chứng tỏ các giá trị riêng của nó là $+1$ và $-1$, hai số thực. (b) Tìm các vectơ riêng có độ dài 1. (c) Một photon ở trạng thái thứ nhất trong hai trạng thái ấy. Dùng @eq:brk-prob để tìm xác suất của $+1$ và của $-1$. Có gì không ổn? (d) Tính @eq:brk-mean với trạng thái $\bigl(\lvert\mathrm{H}\rangle + i\,\lvert\mathrm{V}\rangle\bigr)/\sqrt2$. Một đồng hồ đo có thể chỉ số ấy không?
:::

::: exercise exr:brk-momentum (Động lượng có được phép không?) {level=3 kind=derivation}
Với hàm sóng, tích trong có toán tử ở giữa là $\int\phi^*\,\hat{A}\,\psi\,\mathrm{d}x$. (a) Dùng tích phân từng phần, hãy chứng minh rằng $\hat{p} = -i\hbar\,\mathrm{d}/\mathrm{d}x$ thoả mãn @eq:brk-hermitian-bracket, nếu $\phi$ và $\psi$ bằng không ở xa. (b) Hãy chứng minh rằng đạo hàm $\mathrm{d}/\mathrm{d}x$ không có thừa số phía trước thì không thoả mãn. (c) Cho cả hai toán tử tác dụng lên $e^{ikx}$, và tìm hai giá trị riêng. Chúng khớp với (a) và (b) thế nào? (d) Số $i$ trong $\hat{p}$ làm nhiệm vụ gì?
:::
