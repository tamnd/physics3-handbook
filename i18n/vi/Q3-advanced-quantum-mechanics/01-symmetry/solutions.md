---
title: Lời giải
source: content/Q3-advanced-quantum-mechanics/01-symmetry/solutions.md
source_hash: "dcf6ef4e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sym-what
1. Mọi thí nghiệm có cảm nhận trọng lực: một con lắc, một cốc nước, chính cơ thể bạn. Lẽ ra phải lật cả Trái Đất.
2. Phép quay $\hat{R}$. Ba lần quay thì như không làm gì, và còn lại một lần.
3. Phép thử thứ hai. Các tích trong giữ nguyên, nhưng sóng đã dời bây giờ thò ra ngoài hộp ở một phía, hoặc nó có một bước nhảy ở thành hộp. Với nó, định luật của chiếc hộp không còn như cũ.
:::

::: answer chk:sym-operators
1. Có. Cả hai cột đều có độ dài 1. Với dấu sao, cột thứ nhất là $(1, -i)/\sqrt2$, và các tích là $\frac12$ và $(-i)(-i)/2 = -\frac12$. Tổng của chúng bằng không.
2. Trước đó, trung bình dọc theo $z$ là $0{,}36 - 0{,}64 = -0{,}28$, còn dọc theo $y$ là $2 \times 0{,}6 \times 0{,}8 = 0{,}96$. Dọc theo $x$, nó bằng không. Vậy spin chỉ gần đúng theo $+y$, hơi thấp hơn xích đạo. Sau đó, thành phần dọc theo $y$ là $-0{,}96$, còn hai thành phần kia vẫn như cũ.
3. $\hat{A}\hat{U}$ là phản unita, $\hat{A}\hat{U}\hat{B}$ là unita, và $\hat{A}\hat{A}\hat{A}$ là phản unita. Hãy đếm các dấu sao.
:::

::: answer chk:sym-wigner
1. Phản unita. Các ảnh $y$, $x$, $z$ của ba trục khớp với bàn tay trái.
2. Unita. Các ảnh $y$, $z$, $x$ khớp với bàn tay phải. Đó là phép quay $120°$ quanh hướng $(1, 1, 1)$.
3. Không. Toán tử được xác định, chỉ còn tuỳ ý một thừa số chung, và $-1$ là một thừa số như thế. Nó không làm gì với một trạng thái. Chỉ có thể thấy nó khi phần đã quay gặp một phần khác không quay.
:::

::: answer chk:sym-steps
1. $e^{-ib(\hat{p}_1 + \hat{p}_2)/\hbar}$, với toán tử động lượng của cả hai hạt. Động lượng toàn phần được bảo toàn. Động lượng của riêng một hạt thì không.
2. Định luật vẫn như cũ sau một phép dời dọc theo $x$ hay $y$ và sau một phép quay quanh $z$. Vậy $\hat{p}_x$, $\hat{p}_y$ và $\hat{L}_z$ được bảo toàn.
3. Nó chỉ có thể nhân trạng thái với một thừa số $e^{i\delta}$. Trạng thái đã biến đổi có cùng năng lượng, mà chỉ có một trạng thái như thế.
:::

::: answer chk:sym-parity
1. Mômen lực là vectơ trục, vì hai dấu triệt tiêu nhau. Trong $\mathbf{p}\times\mathbf{B}$, chỉ $\mathbf{p}$ đổi dấu, nên tích là vectơ cực. Nó phải như vậy, vì nó cho một lực.
2. Tích trong thứ nhất và tích trong thứ ba. Tích trong thứ nhất có bốn thừa số lẻ, ba từ $\hat{x}^3$ và một từ $\lvert1\rangle$, còn tích trong thứ ba có hai. Tích trong thứ hai có ba thừa số lẻ và bằng không.
3. $2 \times 10 \times 6 = 120$.
:::

## Đối xứng là gì

::: answer exr:sym-square
(a) 8: bốn phép quay, đi $0°$, $90°$, $180°$ và $270°$, và bốn cái gương. (b) 24. Chẳng hạn chỉ hoán đổi chỗ 1 và chỗ 2. (c) Cái gương qua một đường chéo. Theo thứ tự ngược lại, đó là cái gương qua đường chéo kia. (d) 4: không làm gì, nửa vòng quay, và hai cái gương.
:::

::: solution exr:sym-square
(a) Hai đường gương đi qua trung điểm của hai cạnh đối diện, và hai đường đi qua hai đỉnh đối diện. Không thể có nhiều hơn tám. Đỉnh 1 có thể đến bốn chỗ. Sau đó, đỉnh 2 bên cạnh nó có thể đến hai chỗ, ở bên này hoặc bên kia. Rồi mọi thứ còn lại đã được định đoạt.

(b) Nguyên tử thứ nhất có 4 chỗ, nguyên tử tiếp theo có 3, và nguyên tử sau nữa có 2: $4 \times 3 \times 2 = 24$. Hãy hoán đổi 1 và 2, và để yên 3 và 4. Trước đó, 1 và 3 ở hai đầu một đường chéo. Bây giờ 1 đứng ở chỗ cũ của 2, ngay cạnh 3. Vậy khoảng cách từ 1 đến 3 trước đó bằng $\sqrt2$ cạnh, còn bây giờ bằng một cạnh.

(c) Hãy dùng một điểm có toạ độ $(x, y)$ tính từ tâm. Phần tư vòng quay biến nó thành $(-y, x)$. Sau đó gương đổi dấu của số thứ nhất, và ta có $(y, x)$. Đó là cái gương qua đường chéo từ góc dưới bên trái lên góc trên bên phải. Theo thứ tự ngược lại, gương cho $(-x, y)$, rồi phép quay biến nó thành $(-y, -x)$. Đó là cái gương qua đường chéo kia.

(d) Phần tư vòng quay sẽ đặt một cạnh dài lên một cạnh ngắn, và hai cái gương qua đường chéo cũng vậy. Những gì còn lại là không làm gì, quay $180°$, và hai cái gương qua trung điểm của các cạnh. Càng ít khoảng cách bằng nhau thì càng ít đối xứng còn lại.
:::

## Hai loại toán tử

::: answer exr:sym-three-tables
(a) $\hat{A}$ và $\hat{B}$. (b) Chẳng hạn $-0{,}6i$ thay cho $0{,}6i$. (c) $\hat{B}\hat{B}$ có các hàng $(0, 1)$ và $(1, 0)$. Hai lần thì nó biến $\lvert{+z}\rangle$ thành $\lvert{-z}\rangle$. Một lần thì nó cho một trạng thái có xác suất $\frac12$ cho mỗi kết quả.
:::

::: solution exr:sym-three-tables
(a) *$\hat{A}$.* Bình phương trong mỗi cột là $\frac12$ và $\frac12$. Các tích của hai cột là $\frac12$ và $-\frac12$. Nó là unita.

*$\hat{B}$.* Độ lớn của $1 + i$ và của $1 - i$ là $\sqrt2$, nên mỗi số có bình phương $\frac14 \times 2 = \frac12$. Để tính các tích, hãy đặt dấu sao vào cột thứ nhất: $\frac14(1 - i)(1 - i) = -\frac{i}{2}$ và $\frac14(1 + i)(1 + i) = +\frac{i}{2}$. Tổng bằng không, và $\hat{B}$ là unita.

*$\hat{C}$.* Cả hai cột đều có độ dài 1. Các tích là $0{,}8 \times 0{,}6i$ và $0{,}6 \times 0{,}8i$, tổng là $0{,}96i$. Nó không unita.

(b) Một trong hai tích phải đổi dấu. Với $-0{,}6i$ ở hàng thứ nhất, chúng là $-0{,}48i$ và $+0{,}48i$.

(c) Trên đường chéo là $\frac14\bigl((1 + i)^2 + (1 - i)^2\bigr) = \frac14(2i - 2i) = 0$. Bên cạnh đường chéo là $\frac14 \times 2\,(1 + i)(1 - i) = 1$. Vậy $\hat{B}\hat{B}$ hoán đổi hai biên độ, như $\hat{\sigma}_x$. Sau một bước, $\lvert{+z}\rangle$ đã thành $\frac12(1 + i, 1 - i)$, và mỗi số có bình phương độ lớn $\frac12$. Trong đời thường không có việc nào như vậy: làm một lần thì kết quả còn bỏ ngỏ, còn làm hai lần thì chắc chắn lật ngược spin.
:::

::: answer exr:sym-four-maps
(a) R, chẳng hạn với $\lvert{+x}\rangle$ và $\lvert{-x}\rangle$. (b) P và S là unita, Q là phản unita. (c) P: $x \to x$, $y \to -y$, $z \to -z$. Q: $x \to x$, $y \to y$, $z \to -z$. S: $x \to y$, $y \to -x$, $z \to z$. (d) Như không làm gì.
:::

::: solution exr:sym-four-maps
(a) R biến cả $(1, 1)/\sqrt2$ lẫn $(1, -1)/\sqrt2$ thành $(1, 1)/\sqrt2$. Xác suất trước đó là 0, và bây giờ thành 1.

(b) P và S là bảng số. P có các hàng $(0, 1)$ và $(1, 0)$, còn S có 1 và $i$ trên đường chéo. Cả hai đều có đủ hai dấu hiệu. Q đặt dấu sao vào danh sách rồi dùng bảng của P.

(c) Hãy cho mỗi phép tác dụng lên danh sách của ba hướng.

*P* là $\hat{\sigma}_x$. Nó để yên $(1, 1)$. Nó biến $(1, i)$ thành $(i, 1) = i\,(1, -i)$, nên $y$ đi đến $-y$. Nó hoán đổi $(1, 0)$ và $(0, 1)$. Đó là nửa vòng quay quanh $x$.

*Q* trước hết biến $y$ thành $-y$, rồi P lại biến $-y$ thành $y$. Vậy $x$ và $y$ ở yên, còn $z$ đi đến $-z$. Đó là cái gương có mặt phẳng là mặt phẳng xích đạo.

*S* biến $(1, 1)$ thành $(1, i)$, nên $x$ đi đến $y$. Nó biến $(1, i)$ thành $(1, -1)$, nên $y$ đi đến $-x$. Đó là một phần tư vòng quay quanh $z$.

(d) $(b^*, a^*)$ lại trở về $(a, b)$. Với một cái gương thì chẳng có gì lạ. Nhưng đừng vội tin lúc nào cũng thế. Phép biến đổi của @eq:sym-opposite, làm hai lần, cho $(-a, -b)$, và dấu trừ này có những hệ quả ở phần sau của tập sách.
:::

::: hint exr:sym-map
Với câu (b), hãy giơ ba ngón tay làm ba ảnh, hoặc lấy tích có hướng của hai ảnh đầu. Với câu (c), trước hết hãy hỏi hướng nào ở yên.
:::

::: answer exr:sym-map
(a) A đưa $x$ đến $z$, $y$ đến $y$ và $z$ đến $-x$. B đưa $x$ đến $z$, $y$ đến $y$ và $z$ đến $x$. (b) B. (c) Phép quay $-90°$ quanh $y$. Bảng của nó có các hàng $(1, 1)/\sqrt2$ và $(-1, 1)/\sqrt2$. (d) Cả hai đưa nó đến $(0, 1, 1)/\sqrt2$. (e) Từ trường đã làm phép A.
:::

::: solution exr:sym-map
(a) Trong mỗi nhóm chỉ có một cột dài. Phần nhỏ còn lại là độ tản mát của phép đo.

(b) Với A, các ảnh là $z$, $y$, $-x$. Hãy thử chúng bằng tích có hướng: $\mathbf{z}\times\mathbf{y} = -\mathbf{x}$, và đó chính là ảnh thứ ba. Vậy chúng khớp với bàn tay phải, và A là một phép quay. Với B, ảnh thứ ba là $+\mathbf{x}$. Vậy các ảnh khớp với bàn tay trái, và B là phản unita.

(c) $y$ ở yên, nên nó là trục. Phép quay quanh $y$ theo góc dương đưa $z$ về phía $x$. Ở đây $z$ đi đến $-x$, nên góc là $-90°$. Với $\cos45° = 0{,}707$ và $\sin(-45°) = -0{,}707$, @eq:spn-turn cho
$$ \cos\tfrac{\alpha}{2} - i\,\hat{\sigma}_y\sin\tfrac{\alpha}{2} = \frac{1}{\sqrt2}\begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix} . $$
Hãy thử nó với $(1, 1)/\sqrt2$. Nó cho $(1, 0)$, đúng như phải thế.

(d) Ảnh của một tổng các hướng là tổng các ảnh. Cả hai phép đều biến $x + y$ thành $z + y$. Chỉ với hướng này, bạn không phân biệt được A và B.

(e) Từ trường tác dụng theo dòng thời gian, nên nó chỉ làm được phép unita A. Với B, có người đã chuẩn bị một nhóm spin thứ hai rồi so sánh hai nhóm.
:::

## Những bước nhỏ

::: answer exr:sym-step-count
(a) Xem lời giải. (b) 124 bước. (c) Xem lời giải. (d) $89{,}8°$.
:::

::: solution exr:sym-step-count
(a) Một bước có độ dài $\sqrt{1 + \theta^2/N^2}$. $N$ bước nhân $N$ thừa số như thế với nhau. Với $u$ nhỏ, luỹ thừa $(1 + u)^{N/2}$ vào khoảng $1 + Nu/2$, và với $u = \theta^2/N^2$, đó là $1 + \theta^2/2N$.

(b) $\theta = \pi/2$ cho $\theta^2 = 2{,}47$. Từ $2{,}47/2N = 0{,}01$ suy ra $N = 123{,}4$, nên bạn cần 124 bước. Sai số chỉ giảm theo $1/N$. Muốn sai 0,01 phần trăm, bạn cần hơn 12 000 bước.

(c) Số ở trên vạch chia và số ở dưới là liên hợp của nhau. Vậy chúng có cùng độ lớn, và thương có độ dài 1. Một bước như thế là unita với mọi độ lớn, kể cả bước lớn. Vì lí do này, các chương trình theo dõi một hàm sóng thường dùng nó.

(d) Số ở trên có góc $-\arctan(\theta/2N)$, và số ở dưới có góc ngược lại. Vậy một bước quay kim đi $2\arctan(\theta/2N)$. Với $N = 10$ và $\theta = 1{,}5708$, đó là $2\arctan0{,}07854 = 0{,}15676$. Mười bước cho 1,5676, tức là $89{,}8°$. Độ dài thì đúng hoàn toàn, còn góc chỉ sai $0{,}2°$.
:::

::: hint exr:sym-kick
Với câu (a), hãy cho toán tử tác dụng lên sóng $e^{ipx/\hbar}$. Với câu (c), hãy viết ra mỗi thứ tự biến $\psi(x)$ thành gì, từng bước một. Với câu (e), hãy hỏi phép dời $b$ cho con số nào với một sóng có động lượng $p$.
:::

::: answer exr:sym-kick
(a) $p$ thành $p + q$, và phần tử sinh là $-\hat{x}$. (b) Nó qua phép thử thứ nhất và trượt phép thử thứ hai. (c) Xem lời giải. (d) Khi $qb = nh$ với $n$ là số nguyên. Cú đẩy nhỏ nhất là $q = \qty{1.33e-24}{kg.m/s}$, với một electron là $\qty{1.45e6}{m/s}$. (e) Tinh thể chỉ có thể thay đổi động lượng của electron dọc theo hàng nguyên tử theo từng bước $h/b$.
:::

::: solution exr:sym-kick
(a) $e^{iqx/\hbar}\,e^{ipx/\hbar} = e^{i(p + q)x/\hbar}$. Mỗi sóng có động lượng xác định nhận động lượng $p + q$. Hãy so $e^{iq\hat{x}/\hbar}$ với $e^{-iq\hat{G}/\hbar}$. Vậy $\hat{G} = -\hat{x}$. Vị trí tạo ra những cú đẩy, như động lượng tạo ra những phép dời.

(b) Một thừa số có độ lớn 1 ở mỗi chỗ để yên mọi tích trong, nên phép thử thứ nhất được vượt qua. Với phép thử thứ hai, phần tử sinh phải giao hoán với $\hat{H} = \hat{p}^2/2m$. Nhưng $[\hat{x}, \hat{H}] = i\hbar\hat{p}/m$ khác không (@eq:cmt-energy). Bó sóng được đẩy và bó sóng không được đẩy ngày càng xa nhau. Chuyển sang một điểm nhìn đang chuyển động vẫn là một đối xứng của tự nhiên, nhưng nó cần một cú đẩy cùng với một phép dời lớn dần.

(c) Cho $\hat{W}\hat{T}$ tác dụng lên $\psi$. Phép dời cho $\psi(x - b)$, và cú đẩy biến nó thành $e^{iqx/\hbar}\,\psi(x - b)$. Theo thứ tự ngược lại, cú đẩy cho $e^{iqx/\hbar}\,\psi(x)$, và phép dời thay $x$ bằng $x - b$ ở mọi chỗ. Kết quả là $e^{iq(x - b)/\hbar}\,\psi(x - b)$. Kết quả thứ nhất bằng $e^{iqb/\hbar}$ nhân với kết quả thứ hai.

(d) Thừa số bằng 1 nếu $qb/\hbar$ là bội của $2\pi$, tức là $qb = nh$. Với $n = 1$ và $b = \qty{0.50}{nm}$, đó là $q = \qty{6.626e-34}{J.s}/\qty{5.0e-10}{m} = \qty{1.33e-24}{kg.m/s}$. Chia cho khối lượng electron, ta được $\qty{1.45e6}{m/s}$.

(e) Bước $\hat{T}(b)$ là một đối xứng của tinh thể, nên giá trị $e^{-ipb/\hbar}$ của nó được bảo toàn. Bản thân động lượng có thể thay đổi, nhưng chỉ những lượng để yên con số này. Đó là $q = nh/b$, chính là những cú đẩy của câu (d). Ở Q1, bạn đã tìm ra cùng những hướng ấy từ các sóng bị một hàng nguyên tử tán xạ.
:::

::: answer exr:sym-hexagon
(a) $-2A$, $-A$, $-A$, $+A$, $+A$, $+2A$. (b) Xem lời giải. (c) Hai mức ở $-A$ và hai mức ở $+A$, do cái gương. (d) Thấp hơn $2A$.
:::

::: solution exr:sym-hexagon
(a) Bây giờ $\hat{R}^6 = 1$, nên các giá trị của $\hat{R}$ là $e^{-2\pi ik/6}$ với $k = 0, \pm1, \pm2, 3$. Như ở vòng ba nguyên tử, $\hat{H} = -A(\hat{R} + \hat{R}^\dagger)$, và năng lượng là $-2A\cos(60°k)$. Các cosin là $1$, $\frac12$, $-\frac12$ và $-1$.

(b) Các đỉnh của lục giác nằm ở những góc $60°k$ tính từ dưới cùng. Độ cao của một đỉnh như thế so với tâm là $-2A\cos(60°k)$. Sáu giá trị của $\hat{R}$ cũng chính là các đỉnh của một lục giác, và năng lượng chỉ hỏi đến cái bóng của chúng trên một trục.

(c) Cái gương hoán đổi $k$ và $-k$, tức là một electron chạy sang trái và một electron chạy sang phải. Với $k = 0$ và $k = 3$, đó là cùng một trạng thái, nên hai mức này đứng một mình.

(d) Hai electron vào $-2A$ và bốn electron vào $-A$. Tất cả là $-8A$. Một cặp nguyên tử có bảng với $-A$ bên cạnh đường chéo, và mức dưới của nó là $-A$. Hai electron ở đó có $-2A$, và ba cặp có $-6A$. Vậy vòng nằm thấp hơn $2A$. Vì thế các nhà hoá học không vẽ benzen với ba liên kết đôi nằm yên một chỗ.
:::

::: hint exr:sym-flux
Với câu (b), hãy dùng điều này: $\lvert k\rangle$ là một trạng thái của $\hat{R}$ ứng với một con số đã biết. Với câu (c), hãy nhìn độ dốc của hai đường cong tại $\varphi = 0$.
:::

::: answer exr:sym-flux
(a) Ba phép quay. (b) $E_k = -2A\cos(\varphi - 120°k)$. Tại $\varphi = 0$, đường thấp nhất là $k = 0$. Đường lúc đầu đi xuống là $k = +1$, và đường đi lên là $k = -1$. (c) Vào khoảng $2\sqrt3\,A\varphi$. (d) Tại $60°$, $120°$ và $180°$. (e) Xem lời giải.
:::

::: solution exr:sym-flux
(a) $\hat{H}$ chỉ chứa $\hat{R}$ và $\hat{R}^\dagger$, nên nó giao hoán với các phép quay. Một cái gương hoán đổi $\hat{R}$ và $\hat{R}^\dagger$. Khi $\varphi \ne 0$, hai toán tử này có thừa số khác nhau, và các gương không còn là đối xứng. Bạn thấy được điều đó ở dòng điện tạo ra từ trường: trong gương, nó chạy theo chiều kia.

(b) $\hat{R}$ cho $e^{-2\pi ik/3}$. Vậy ngoặc là $e^{i(\varphi - 120°k)}$ cộng với liên hợp của nó, tức là hai lần cosin. Khi $\varphi$ nhỏ và $k = +1$, góc là $-120° + \varphi$. Cosin của nó tăng, và năng lượng giảm.

(c) Cái gương là lí do khiến hai mức có chung năng lượng, và nó không còn nữa. Đạo hàm của $-2A\cos(\varphi \mp 120°)$ tại $\varphi = 0$ là $\mp2A\sin120° = \mp\sqrt3\,A$. Vậy hai mức rời nhau một khoảng $2\sqrt3\,A\varphi = 3{,}46\,A\varphi$, với $\varphi$ tính bằng radian. Một electron chạy sang trái và một electron chạy sang phải là hai nam châm nhỏ có hướng ngược nhau.

(d) Tại $60°$, hai mức dưới gặp nhau ở $-A$. Tại $120°$, hai mức trên gặp nhau ở $+A$. Tại $180°$, hai mức dưới lại gặp nhau.

(e) Các mức chỉ phụ thuộc vào ba số $e^{i\varphi}e^{-2\pi ik/3}$. Với $\varphi = 120°$, bản thân thừa số $e^{i\varphi}$ là một căn bậc ba của 1. Nó đổi chỗ ba căn cho nhau, và cả bộ vẫn là bộ cũ. Một electron đi một vòng quanh nhận pha $3\varphi = 360°$, và không thể nhận ra kim đã quay trọn một vòng. Chương 6 trở lại với pha này.
:::

## Tính chẵn lẻ

::: answer exr:sym-signs
(b), (c), (f) và (g) đổi dấu. (a), (d) và (e) thì không. (h) Chỉ (d) và (e).
:::

::: solution exr:sym-signs
(a) $\mathbf{r}\times\mathbf{F}$ có hai thừa số lẻ, nên nó giữ nguyên. (b) và (c) là vận tốc hoặc dòng của điện tích, và chúng quay ngược lại. (d) Cả $\mathbf{d}$ và $\mathbf{E}$ đều đổi dấu, và tích giữ nguyên. (e) Cả $\boldsymbol{\mu}$ và $\mathbf{B}$ đều là vectơ trục, và tích giữ nguyên. (f) $\mathbf{S}$ giữ nguyên còn $\mathbf{E}$ đổi dấu, nên tích đổi dấu. (g) $\mathbf{L}$ giữ nguyên còn $\mathbf{r}$ đổi dấu, nên tích đổi dấu. Dù vậy, với một quỹ đạo thật thì nó bằng không, vì $\mathbf{L}$ vuông góc với $\mathbf{r}$.

(h) Nếu phép nghịch đảo là một đối xứng, $\hat{H}$ phải giao hoán với $\hat{\Pi}$. Vậy mỗi số hạng phải giữ nguyên. Các tích (d) và (e) qua được. Tích (f) là năng lượng của một spin mang một lưỡng cực điện. Người ta đã tìm nó hơn 70 năm, và chưa ai tìm thấy.
:::

::: answer exr:sym-coil
(a) Theo chiều ngược lại. (b) Theo cùng hướng với kim thật. (c) Theo hướng ngược lại. (d) Không. Xem lời giải.
:::

::: solution exr:sym-coil
(a) Gương song song với trục. Phía trước của vòng vẫn ở phía trước trong ảnh, nhưng trái và phải đổi cho nhau. Vậy dòng điện chạy sang phải ở phía trước thì trong ảnh chạy sang trái.

(b) Một mũi tên song song với gương có ảnh chỉ cùng một hướng.

(c) Dòng điện trong ảnh chạy theo chiều kia, nên từ trường của nó chỉ theo hướng kia. Kim sẽ phải theo nó.

(d) Kim la bàn không phải là một mũi tên vẽ bằng sơn. Bên trong nam châm, các electron có spin và đi vòng quanh, và chính chúng tạo ra từ trường của nó. Trong ảnh, mọi dòng điện nhỏ ấy chạy theo chiều kia. Vậy đầu vốn là cực bắc thì trong ảnh là cực nam, dù lớp sơn trên nó trông vẫn thế. Một chiếc kim được *chế tạo* giống như ảnh có cực bắc ở đầu kia, và nó chỉ đúng như định luật đòi hỏi. Các tên "bắc" và "nam" chỉ là nhãn, và định luật về từ trường giữ được cái gương. Chỗ sai là đã coi vectơ trục $\boldsymbol{\mu}$ như một vectơ cực. Coban của bà Wu thì khác. Ở đó, các electron bay ra là những hạt thật trên những đường đi thật, và bạn không sửa được bức tranh bằng sơn.
:::

::: answer exr:sym-zero
(a) Tích trong thứ nhất và thứ hai. (b) $\langle0\rvert\,\hat{x}^2\,\lvert4\rangle$. (c) Với mọi câu trả lời của (a).
:::

::: solution exr:sym-zero
(a) Hãy đếm các thừa số lẻ. $\langle0\rvert\,\hat{x}^3\,\lvert0\rangle$ có 3: bằng không. $\langle1\rvert\,\hat{x}\hat{p}\,\lvert2\rangle$ có 1, 1 và 1, tất cả là 3: bằng không. $\langle1\rvert\,\hat{p}\,\lvert2\rangle$ có 2: được phép. $\langle3\rvert\,\hat{x}^4\,\lvert1\rangle$ có 6: được phép. $\langle0\rvert\,\hat{x}^2\,\lvert4\rangle$ có 2: được phép.

(b) $\hat{x}$ là tổng của một bậc lên và một bậc xuống trên chiếc thang. $\hat{x}^2$ đi nhiều nhất hai bậc. Từ 4, nó đến được 2, 4 và 6, và không bao giờ đến 0.

(c) Lực mới cũng như nhau ở hai phía, nên các trạng thái của nó lần lượt là chẵn và lẻ. Những số không do tính chẵn lẻ vẫn là số không. Nhưng không còn chiếc thang có các bậc bằng nhau nữa, và bây giờ tích trong ở (b) không nhất thiết bằng không.
:::

::: hint exr:sym-four-wells
Cái gương hoán đổi giếng 1 và giếng 4, và hoán đổi giếng 2 và giếng 3. Với câu (b), hãy cho $\hat{H}$ tác dụng lên từng trạng thái trong bốn trạng thái cơ sở của bạn.
:::

::: answer exr:sym-four-wells
(a) $(1, 0, 0, 1)/\sqrt2$, $(0, 1, 1, 0)/\sqrt2$, $(1, 0, 0, -1)/\sqrt2$ và $(0, 1, -1, 0)/\sqrt2$. (b) Hai khối, xem lời giải. (c) $-1{,}618$, $-0{,}618$, $0{,}618$ và $1{,}618$. (d) C, A, D, B theo thứ tự năng lượng tăng dần. (e) Chẵn, lẻ, chẵn, lẻ.
:::

::: solution exr:sym-four-wells
(b) $\hat{H}$ biến $(1, 0, 0, 1)$ thành $-(0, 1, 1, 0)$. Nó biến $(0, 1, 1, 0)$ thành $-(1, 1, 1, 1)$, tức là trừ tổng của hai trạng thái chẵn. Với các trạng thái lẻ, nó biến $(1, 0, 0, -1)$ thành $-(0, 1, -1, 0)$, và biến $(0, 1, -1, 0)$ thành $(-1, 1, -1, 1)$. Vậy hai khối là
$$ \text{chẵn:}\;\begin{pmatrix} 0 & -1 \\ -1 & -1 \end{pmatrix} , \qquad \text{lẻ:}\;\begin{pmatrix} 0 & -1 \\ -1 & 1 \end{pmatrix} . $$

(c) Với khối chẵn, $E(E + 1) = 1$, nên $E = \frac12(-1 \pm \sqrt5)$. Đó là $0{,}618$ và $-1{,}618$. Với khối lẻ, $E(E - 1) = 1$, cho $E = 1{,}618$ và $E = -0{,}618$. Bạn đã giải hai phương trình bậc hai thay cho một phương trình bậc bốn.

(d) Trong trạng thái có năng lượng $E$, biên độ thứ nhất bằng $-1/E$ lần biên độ thứ hai, theo hàng thứ nhất của $\hat{H}$. Với mức thấp nhất, con số này là 0,618, và mọi biên độ cùng dấu: hình C. Với $-0{,}618$, hai biên độ ngoài lớn hơn, và trạng thái là lẻ: hình A. Với $0{,}618$, hai biên độ ngoài lớn hơn và trái dấu với hai biên độ trong, và trạng thái là chẵn: hình D. Với $1{,}618$, dấu thay đổi từ giếng này sang giếng kế tiếp: hình B.

(e) Mỗi bước lên thang thêm một lần đổi dấu, nên chẵn và lẻ thay phiên nhau. Bạn đã biết điều này từ những giếng ở Q2 (@sec:sst-shape).
:::
