---
title: Bài tập
source: content/M3-analytical-mechanics/07-rigid-bodies/exercises.md
source_hash: "3f7c3881"
translator: agent:m1ch12
reviewed_by: ""
---

## Vật quay như thế nào

::: exercise exr:rgd-two-turns {level=1 kind=computation}
Gọi $\mathsf{R}_z$ là phép quay $90^\circ$ quanh trục $z$, và $\mathsf{R}_x$ là phép quay $90^\circ$ quanh trục $x$. Cả hai đều ngược chiều kim đồng hồ khi nhìn từ đầu mút của trục. (a) Viết hai ma trận. (b) Tìm $\mathsf{R}_x\mathsf{R}_z$ và $\mathsf{R}_z\mathsf{R}_x$, và cho biết mỗi ma trận đưa vectơ $(1, 0, 0)$ tới đâu. (c) Bây giờ cho một vật quay với $\mathsf{R}(t) = \mathsf{R}_z(\Omega t)\,\mathsf{R}_x(\omega t)$. Dùng quy tắc cộng vận tốc góc để tìm $\boldsymbol\omega$ trong hệ trục của phòng.
:::

::: exercise exr:rgd-screw {level=1 kind=computation}
(a) Chiếc điện thoại rời tay bạn với tâm đi thẳng lên với vận tốc \qty{3.0}{m/s}, trong khi nó quay \qty{10}{rad/s} quanh một trục nằm ngang $x$. Tìm trục vít và bước vít của nó tại thời điểm đó. Những điểm nào của điện thoại, hay của không gian quanh nó, đứng yên? (b) Một vật có $\boldsymbol\omega = (0, 0, 2)\,\unit{rad/s}$, và điểm của nó tại gốc tọa độ chuyển động với $(1; 0; 0{,}5)\,\unit{m/s}$. Tìm trục vít, bước vít và tốc độ trượt.
:::

::: exercise exr:rgd-cone {level=2 kind=derivation}
Một hình nón đặc có nửa góc ở đỉnh là $\alpha$ nằm nghiêng trên mặt bàn và lăn không trượt. Đỉnh của nó đứng yên tại một điểm, và đường tiếp xúc quay hết một vòng trong thời gian $T$. (a) Giải thích vì sao $\boldsymbol\omega$ nằm dọc đường tiếp xúc. (b) Viết $\boldsymbol\omega$ thành tổng của sự quay của trục nón quanh phương thẳng đứng và sự quay của nón quanh trục của chính nó. Tìm độ lớn của mỗi phần. (c) Với $\alpha = 30^\circ$ và $T = \qty{2.0}{s}$, tìm $\lvert\boldsymbol\omega\rvert$.
:::

## Tenxơ quán tính và các trục của nó

::: exercise exr:rgd-trace {level=1 kind=derivation}
(a) Lấy ba trục vuông góc với nhau qua một điểm. Chứng tỏ rằng tổng các mômen của một vật quanh chúng bằng $2\sum m\,r^2$, dù chọn trục thế nào. (b) Dùng điều này để tìm mômen của một quả cầu đặc quanh một đường kính trong hai dòng, từ $\int r^2\,\mathrm{d}m = \tfrac35MR^2$. (c) Một vỏ cầu mỏng có toàn bộ khối lượng ở bán kính $R$. Tìm mômen của nó quanh một đường kính theo cùng cách.
:::

::: exercise exr:rgd-cube {level=2 kind=computation}
Khối lập phương gỗ dẻ gai của F4 có cạnh $a = \qty{5.0}{cm}$ và khối lượng \qty{85}{g}. Đặt gốc tọa độ tại một đỉnh và các trục dọc theo các cạnh (@fig:rgd-exr-cube). (a) Dùng @eq:rgd-parallel để tìm tenxơ quán tính của nó quanh đỉnh. (b) Tìm các mômen chính và các trục chính quanh đỉnh. (c) Khối lập phương được treo ở đỉnh ấy vào một móc nhỏ và dao động nhẹ. Dùng @sec:sml-linearize để tìm chu kì. Vì sao chu kì không phụ thuộc vào hướng dao động?
:::

::: figure fig:rgd-exr-cube {fig=m3-07-exr-cube width=0.6}
Khối lập phương cạnh $a$ với gốc tọa độ tại một đỉnh và các trục dọc theo các cạnh. Đường chéo chính chạy từ đỉnh ấy tới đỉnh đối diện.
:::

::: exercise exr:rgd-square {level=2 kind=derivation}
Một chiếc thước thợ mộc gồm hai thanh thẳng mảnh, mỗi thanh khối lượng $m$ và chiều dài $l$. Chúng được nối vuông góc tại góc $O$ (@fig:rgd-exr-square). (a) Tìm tenxơ quán tính của thước quanh $O$, với các trục dọc theo hai thanh. Chứng tỏ rằng mọi đường thẳng qua $O$ trong mặt phẳng của thước đều là trục chính. (b) Tìm tenxơ của thước quanh khối tâm, cùng các trục chính và mômen chính tại đó. (c) Kiểm tra cả hai kết quả bằng quy tắc tam giác @eq:rgd-triangle.
:::

::: figure fig:rgd-exr-square {fig=m3-07-exr-square width=0.5}
Chiếc thước thợ mộc gồm hai thanh dài $l$ nối với nhau tại góc $O$. Khối tâm của nó nằm trên đường phân giác của góc vuông, tại $(l/4, l/4)$.
:::

::: exercise exr:rgd-balance {level=2 kind=computation}
Một bánh xe ô tô có hai quả chì cân bằng \qty{30}{g}, cả hai ở bán kính \qty{0.20}{m}. Một quả nằm ở vành trong, cách mặt phẳng giữa của bánh \qty{8.0}{cm} về một phía. Quả kia nằm ở vành ngoài, cách \qty{8.0}{cm} về phía bên kia, và ở phía đối diện qua trục bánh. Lấy $z$ dọc theo trục bánh. (a) Chứng tỏ rằng hai quả chì không đẩy khối tâm ra khỏi trục bánh. (b) Tìm các tích quán tính mà chúng thêm vào. (c) Xe chạy với vận tốc \qty{15}{m/s} trên các bánh bán kính \qty{0.30}{m}. Tìm mômen lực mà trục bánh phải cung cấp. (d) Vì sao máy cân bằng phải quay bánh xe, thay vì đặt nó nằm yên trên một lưỡi dao?
:::

## Năng lượng và các đường đi của L

::: exercise exr:rgd-predict-check {level=1 kind=computation}
Quay lại @fig:rgd-predict và dự đoán của bạn. (a) So sánh nó với @ex:rgd-book. (b) Bây giờ cuốn sách được tung ba lần với cùng tốc độ \qty{5.0}{rad/s}, mỗi lần quanh một trục. Lần quay nào mang nhiều năng lượng nhất, và lần nào ít nhất? (c) Giải thích vì sao thứ tự ở (b) ngược với thứ tự trong @ex:rgd-book.
:::

::: exercise exr:rgd-bounds {level=2 kind=derivation}
Cho $I_1 < I_2 < I_3$. (a) Dùng @eq:rgd-separatrix để chứng tỏ rằng một vật tự do có $2K > L^2/I_2$ không bao giờ có $L_1 = 0$. $\mathbf{L}$ của nó đi theo những vòng nào? (b) Chiếc điện thoại của @fig:rgd-opening quay \qty{10}{rad/s} quanh trục 2, với dao động lắc \qty{0.10}{rad/s} quanh trục 1 và quanh trục 3. Tìm dấu của $2K - L^2/I_2$, và cho biết thành phần nào của $\mathbf{L}$ giữ nguyên dấu. (c) Thành phần nào giữ nguyên dấu nếu dao động lắc chỉ quanh trục 1?
:::

::: exercise exr:rgd-flat-spin {level=2 kind=context}
Một vệ tinh hình thanh dài \qty{2.0}{m}, đường kính \qty{0.15}{m}, khối lượng \qty{14}{kg}. Nó được quay 750 vòng mỗi phút quanh trục dài. Bốn ăng-ten dây mảnh nhô ra từ thân, uốn nhẹ ở mỗi vòng quay và biến một ít năng lượng thành nhiệt. (a) Coi nó là một hình trụ đặc đồng chất và tìm các mômen của nó. (b) Không có mômen lực nào, nên $L$ giữ nguyên. Nếu các ăng-ten tiếp tục lấy năng lượng cho tới khi không thể mất thêm nữa, cuối cùng nó quay quanh trục nào, và với tốc độ bao nhiêu? (c) Phần năng lượng bị mất là bao nhiêu? (d) Quy tắc "quay quanh trục có mômen nhỏ nhất là ổn định" có đúng với một vật hơi uốn được không?
:::

## Các phương trình Euler và trục giữa

::: exercise exr:rgd-euler-conserved {level=1 kind=derivation}
(a) Nhân mỗi phương trình của @eq:rgd-euler với $\boldsymbol\tau = \mathbf{0}$ với $\omega_i$ rồi cộng lại. Chứng tỏ rằng $K$ giữ nguyên. (b) Bây giờ nhân mỗi phương trình với $I_i\omega_i$ rồi cộng lại. Chứng tỏ rằng $L^2$ giữ nguyên. (c) Một khối lập phương có ba mômen bằng nhau. Chứng tỏ rằng một khối lập phương tự do giữ nguyên $\boldsymbol\omega$ trong hệ trục của chính nó, và do đó cả trong phòng.
:::

::: exercise exr:rgd-wobble-ellipse {level=2 kind=derivation}
Một vật quay với $\Omega$ quanh trục 1, với các thành phần nhỏ $\eta_2$ và $\eta_3$. (a) Tuyến tính hóa @eq:rgd-euler theo $\eta_2$ và $\eta_3$, rồi rút ra @eq:rgd-wobble cho chúng. (b) Chứng tỏ rằng đầu mút của $(\eta_2, \eta_3)$ chạy quanh một elip, với tỉ số $\eta_3/\eta_2$ tại các điểm rộng nhất bằng $\sqrt{I_2(I_2 - I_1)/\bigl(I_3(I_3 - I_1)\bigr)}$. (c) Chiếc điện thoại bắt đầu với $\eta_2 = \eta_3 = \qty{0.10}{rad/s}$ ở $\Omega = \qty{10}{rad/s}$. Tìm giá trị lớn nhất của $\lvert\eta_2\rvert$ và $\lvert\eta_3\rvert$, rồi so với @fig:rgd-wobbles (a).
:::

::: exercise exr:rgd-flat-body {level=2 kind=derivation}
Một vật phẳng có $I_3 = I_1 + I_2$. (a) Chứng tỏ rằng tốc độ tăng của nó quanh trục giữa là $\lambda = \Omega\sqrt{(I_2 - I_1)/(I_2 + I_1)}$. (b) Một cây vợt tennis có $I_1 = \qty{1.5e-3}{kg m^2}$ quanh cán và $I_2 = \qty{1.5e-2}{kg m^2}$ quanh trục ngang mặt vợt. Nó được ném lộn đầu đuôi với 2 vòng mỗi giây, với một phần trăm dao động lắc quanh trục 3. Tìm $\lambda$ và thời gian giữa hai lần lật. (c) Nó quay bao nhiêu vòng giữa hai lần lật? Chứng tỏ rằng với một phần trăm dao động lắc quanh trục 3, không vật phẳng nào quay ít hơn 1,9 vòng giữa hai lần lật.
:::

::: exercise exr:rgd-wing-nut {level=2 kind=context}
Mô hình hóa một chiếc ốc tai hồng bằng một ống và hai tai mỏng. Ống có khối lượng \qty{4.0}{g}, các bán kính \qty{3.0}{mm} và \qty{6.0}{mm}, và chiều dài \qty{8.0}{mm} dọc trục ren. Mỗi tai có khối lượng \qty{2.5}{g}. Nó là một tấm mỏng nằm trong mặt phẳng chứa trục ren, trải từ 6,0 đến \qty{20}{mm} tính từ trục ren, và cao \qty{12}{mm} dọc trục ấy. Hai tai chĩa ngược chiều nhau dọc trục $x$. (a) Tìm các mômen quanh $x$, quanh trục ren và quanh trục thứ ba. Chứng tỏ rằng trục ren là trục giữa. (b) Chiếc ốc quay ra khỏi bu lông với 2 vòng mỗi giây, với một phần trăm dao động lắc quanh trục có mômen lớn nhất. Tìm $\lambda$ và thời gian giữa hai lần lật. (c) Nó quay bao nhiêu vòng giữa hai lần lật? Quay nhanh hơn có làm thay đổi con số ấy không?
:::

## Con quay đối xứng và bài thực hành

::: exercise exr:rgd-spiral-pass {level=1 kind=computation}
Một quả bóng bầu dục được ném xoáy là một con quay đối xứng dài với $I_3 = 0{,}60\,I$. Nó quay với $\omega_3 = \qty{50}{rad/s}$, với trục lệch $4{,}0^\circ$ so với $\mathbf{L}$. (a) Tìm $\Omega_\mathrm{b}$ và $\Omega_\mathrm{s}$. (b) Tìm góc của $\boldsymbol\omega$ so với trục, và nửa góc ở đỉnh của nón vật và nón không gian. (c) Nhìn từ khán đài, cái nào quay nhanh hơn, quả bóng quanh trục của nó hay mũi quả bóng quanh $\mathbf{L}$?
:::

::: exercise exr:rgd-earth-beat {level=2 kind=data}
Dùng bộ dữ liệu `iers-eop` của @fig:rgd-chandler. (a) Vòng tự do của cực có chu kì 433 ngày, còn vòng hằng năm có chu kì 365,25 ngày. Chứng tỏ rằng chúng trở lại cùng pha sau mỗi 6,4 năm. (b) Một phép khớp cho các năm 2000 đến 2014 cho bán kính 102,5 mas của vòng tự do và 102,3 mas của vòng hằng năm. Cực dao động giữa những khoảng cách nào tính từ vị trí trung bình của nó? Cho kết quả bằng mét trên mặt đất. (c) Một phép khớp cho 2015 đến 2026 cho 34,3 mas và 99,8 mas. Tìm hai khoảng cách ấy. Vì sao đường đi không còn co lại thành một điểm?
:::

::: exercise exr:rgd-lab-plan {level=2 kind=estimation}
Điện thoại của bạn có hình dạng như của ta, nhưng con quay hồi chuyển của nó chỉ đọc được đến $1000^\circ$ mỗi giây. (a) Lần tung quanh $x$ nhanh nhất mà nó ghi được mà không có đỉnh phẳng là bao nhiêu? (b) Ở tốc độ ấy, với dao động lắc năm phần trăm, lần lật đầu tiên đến khi nào? Dùng đường cong của @fig:rgd-window và quy tắc thời gian tỉ lệ với $1/\Omega$. (c) Điện thoại phải bay cao bao nhiêu để chuyến bay bao trọn lần lật, còn dư \qty{0.1}{s}? Bài thực hành có còn an toàn không?
:::
