---
title: "Thí nghiệm: diện tích bằng nhau trên mặt bàn và quỹ đạo của Sao Hỏa"
source: content/M1-mechanics/12-orbits/08-orbit-lab.md
source_hash: "0c56601b"
translator: agent:m1ch12
reviewed_by: ""
---

Hai thí nghiệm kiểm tra các ý tưởng của chương này. Thí nghiệm thứ nhất làm ở nhà. Một con lắc dao động theo một vòng chuyển động dưới một lực xuyên tâm, và bạn quay phim nó từ trên xuống để thấy định luật diện tích và hình dạng quỹ đạo của nó. Thí nghiệm thứ hai là thí nghiệm dữ liệu: bạn khớp một elip với sáu năm vị trí của Sao Hỏa, như Kepler đã làm với dữ liệu của Tycho, và cho $a$ và $e$ cùng độ bất định của chúng.

::: lab lab:spherical-pendulum (Diện tích bằng nhau trên mặt bàn) {kind=home kit=phone}
*Mục tiêu.* Quay phim một con lắc dao động theo một vòng, từ ngay phía trên. Kiểm tra hai dự đoán: sợi dây quét những diện tích bằng nhau quanh điểm nghỉ trong những khoảng thời gian bằng nhau, và đường đi là một elip có điểm nghỉ ở tâm, không ở tiêu điểm.

*Mô hình.* Với dao động nhỏ, quả nặng chuyển động gần như trong một mặt phẳng ngang. Gọi $\mathbf{r}$ là vị trí của nó trong mặt phẳng đó, đo từ điểm nghỉ $O$. Lực căng và trọng lực cùng cho lực nằm ngang $-(mg/\ell)\,\mathbf{r}$, trong đó $\ell$ là chiều dài con lắc. Lực này hướng vào $O$, nên nó là lực xuyên tâm, và theo @der:kepler-second-law sợi dây quét những diện tích bằng nhau quanh $O$ trong những khoảng thời gian bằng nhau. Đó là lực của một lò xo có chiều dài bằng không với $k = mg/\ell$, nên theo @exr:spring-orbit đường đi là một elip có tâm tại $O$. Mỗi tọa độ $x$ và $y$ dao động với tần số góc $\omega = \sqrt{g/\ell}$. Với các trục dọc theo elip, $x = A\cos\omega t$ và $y = B\sin\omega t$, và diện tích quét trong một phần mười chu kì là $\pi AB/10$.

*Dụng cụ.* Một cán chổi và hai ghế có lưng cao bằng nhau. Khoảng $1\ \mathrm{m}$ dây mảnh. Một chai đậy kín $0{,}5\ \mathrm{L}$, chứa nửa chai nước, có một nhãn dán màu trên nắp. Một điện thoại quay phim 60 khung hình mỗi giây, Tracker hoặc một chương trình khác theo dõi một dấu trong video, một thước kẻ và một ít băng dính.

::: safety
Đặt hai ghế quay lưng vào nhau trên một sàn phẳng, cách nhau khoảng 40 cm, và gác cán chổi ngang qua lưng ghế. Dán cán chổi để nó không lăn được. Kiểm tra nút buộc trước mỗi lần chạy. Điện thoại nằm trên cán chổi, không bao giờ ở dưới chai, nơi một chai rơi có thể làm vỡ nó. Dùng một chai nhẹ, đậy kín, và giữ chân, trẻ em và vật nuôi tránh xa khoảng không dưới con lắc.
:::

*Cách làm.* Buộc sợi dây vào giữa cán chổi và buộc chai vào dây ở nắp, sao cho nắp ở dưới cán chổi khoảng $0{,}7\ \mathrm{m}$. Đo $\ell$ từ nút buộc đến giữa phần nước trong chai, gần với khối tâm. Đặt điện thoại trên cán chổi cạnh nút buộc, màn hình hướng lên, sao cho camera sau nhìn thẳng xuống nắp. Dán nó cố định ở đó. Giữ thước ở độ cao của nắp trong vài giây đầu của video, để lấy tỉ lệ, trong khi chai treo yên. Kéo chai sang một bên khoảng 10 cm và thả nó với một cú đẩy nhỏ vuông góc, sao cho nó chuyển động quanh một vòng khoảng 10 cm nhân 4 cm (các bán trục). Quay phim 20 s. Sau đó quay phim một vòng khoảng 10 cm nhân 8 cm, một vòng hẹp và một vòng rộng.

*Phân tích.* Trong Tracker, theo dõi nhãn dán và xuất $t$, $x$ và $y$ cho mỗi khung hình. (1) Tìm chu kì từ những thời điểm $x$ lớn nhất. (2) Khớp đường đi. Lấy tâm là trung bình của $x$ và của $y$ trên các vòng trọn. Xoay các trục để $x$ nằm dọc theo trục dài của đường đi. Trên một vòng trọn, trung bình của $x^2$ là $A^2/2$ và trung bình của $y^2$ là $B^2/2$, và hai trung bình này cho các bán trục $A$ và $B$. Các trung bình dùng mọi khung hình, nên sai số của từng khung hình triệt tiêu nhau. Khoảng cách lớn nhất và nhỏ nhất đến tâm chỉ dùng vài khung hình, và nhiễu của các khung hình đó làm $A$ lớn quá và $B$ nhỏ quá. Tìm điểm nghỉ $O$ từ vài giây video của chai treo yên, trước khi bạn cho nó dao động. (3) Với mỗi cặp khung hình, sợi dây quét một tam giác mảnh có diện tích $\tfrac12 \lvert x_i y_{i+1} - x_{i+1} y_i \rvert$ quanh điểm nghỉ. Cộng các diện tích này trên mỗi phần mười chu kì. (4) Tìm hướng của trục dài trong mỗi vòng.

Bảng cho một bản ghi mẫu. Nó không đến từ một lần chạy thật. Nó đến từ một mô hình máy tính của con lắc đầy đủ với $\ell = 0{,}700\ \mathrm{m}$, lấy mẫu 60 khung hình mỗi giây. Mỗi vị trí có sai số ngẫu nhiên 1 mm, cỡ sai số của một video điện thoại cẩn thận. Các lần chạy của bạn cho những con số loại này. Các vòng dự định là 10 cm nhân 4 cm, 10 cm nhân 8 cm, 15 cm nhân 3 cm và 15 cm nhân 10 cm. Thả bằng tay không cho đúng vòng dự định, nên bảng cho các bán trục mà bước 2 khớp với vòng đầu tiên của mỗi lần chạy.

| Vòng, $A$ nhân $B$ đã khớp | Chu kì | Tâm cách $O$ | Tiêu điểm cách tâm | Diện tích mỗi phần mười chu kì | Góc quay của trục mỗi chu kì |
| --- | --- | --- | --- | --- | --- |
| 9,96 cm nhân 3,97 cm | $1{,}6680 \pm 0{,}0022\ \mathrm{s}$ | 0,6 mm | 9,1 cm | $12{,}38 \pm 0{,}57\ \mathrm{cm^2}$ | $1{,}09^\circ$ |
| 9,99 cm nhân 7,91 cm | $1{,}6692 \pm 0{,}0010\ \mathrm{s}$ | 0,3 mm | 6,1 cm | $24{,}81 \pm 0{,}47\ \mathrm{cm^2}$ | $2{,}25^\circ$ |
| 14,80 cm nhân 2,98 cm | $1{,}6620 \pm 0{,}0027\ \mathrm{s}$ | 1,6 mm | 14,5 cm | $13{,}99 \pm 0{,}57\ \mathrm{cm^2}$ | $1{,}23^\circ$ |
| 14,94 cm nhân 9,81 cm | $1{,}6627 \pm 0{,}0016\ \mathrm{s}$ | 0,7 mm | 11,3 cm | $46{,}24 \pm 1{,}09\ \mathrm{cm^2}$ | $4{,}04^\circ$ |

Dấu "$\pm$" của các diện tích là độ phân tán của mười diện tích trong một chu kì, một độ lệch chuẩn. @fig:spherical-pendulum cho thấy cách bố trí và đường đi của vòng thứ nhất.

::: figure fig:spherical-pendulum {fig=m1-12-spherical-pendulum width=1.0 alt="Two panels. Left: a side view of two chairs with a broom handle across their backs; a string hangs from the middle of the handle to a small bottle, and a phone lies on the handle next to the knot, with dashed lines showing its camera looking down. Right: a flat ellipse, the path of the bottle seen from above, with the rest point O at its centre. Ten slices from O, shaded in turn, are swept in equal times and have equal areas. Two hollow marks on the long axis, far from O, are the foci."}
Thí nghiệm ở nhà. (a) Cách bố trí nhìn từ bên cạnh: một cán chổi gác qua hai ghế, chai treo trên một sợi dây dài $\ell$, và điện thoại trên cán chổi, nhìn xuống. (b) Đường đi của chai mà điện thoại thấy, với một vòng 10 cm nhân 4 cm. Mười hình quạt tô bóng được quét quanh điểm nghỉ $O$ trong những khoảng thời gian bằng nhau, và chúng có diện tích bằng nhau. $O$ là tâm của elip. Các dấu rỗng là các tiêu điểm, nơi Mặt Trời sẽ ở với một quỹ đạo dưới trọng lực.
:::

*So sánh.* Tâm của mỗi đường đi đã khớp nằm cách điểm nghỉ không quá 2 mm, trong khi một tiêu điểm sẽ nằm cách 6 cm đến 15 cm. Vậy tâm lực ở tâm của elip, như lực $-k\mathbf{r}$ dự đoán, và không ở một tiêu điểm, như với lực hấp dẫn. Diện tích của mười lát trong một chu kì khớp nhau trong độ phân tán khoảng 2 đến 5 phần trăm của chúng, điều mà sai số 1 mm của các vị trí giải thích được. Mô hình dự đoán $\pi AB/10$: $12{,}42\ \mathrm{cm^2}$ với vòng thứ nhất. Bản ghi cho $12{,}38 \pm 0{,}57\ \mathrm{cm^2}$, phù hợp. Không phép kiểm tra nào trong số này cần tỉ lệ của video: các tỉ số diện tích và vị trí của tâm cho cùng kết quả khi tính bằng điểm ảnh.

Mô hình không chính xác hoàn toàn, và bản ghi cho thấy ở đâu. Chu kì ngắn hơn $2\pi\sqrt{\ell/g} = 1{,}678\ \mathrm{s}$ từ 0,5 đến 1 phần trăm. Một vòng tròn là một con lắc nón: với vòng 10 cm nhân 8 cm, sợi dây nghiêng khoảng $7{,}4^\circ$, và chu kì $2\pi\sqrt{\ell\cos 7{,}4^\circ/g} = 1{,}671\ \mathrm{s}$ đã đi được phần lớn quãng đường đến giá trị đo. Trục dài cũng quay chậm, theo chiều chai đi vòng. Lực không đúng bằng $-k\mathbf{r}$, và một lí thuyết bậc tiếp theo cho góc quay $(3\pi/4)AB/\ell^2$ radian trong mỗi chu kì [@olsson1981]. Với bốn vòng, góc này là $1{,}09^\circ$, $2{,}18^\circ$, $1{,}21^\circ$ và $4{,}04^\circ$, gần với bản ghi. Một quỹ đạo dưới một lực đúng bằng $-k\mathbf{r}$ hoặc đúng bằng $1/r^2$ thì khép kín, và một thay đổi nhỏ của bất kì lực nào trong hai lực đó làm trục quay, như @fig:precession cho thấy với một lực gần bằng $1/r^2$. Tập R2 trở lại điều này với quỹ đạo của Sao Thủy.
:::

::: lab lab:mars-orbit (Quỹ đạo của Sao Hỏa từ JPL Horizons) {kind=data data=horizons-mars}
*Mục tiêu.* Khớp một elip có Mặt Trời ở một tiêu điểm với sáu năm vị trí của Sao Hỏa. Cho $a$ và $e$ cùng độ bất định của chúng, và kiểm tra định luật diện tích và định luật thứ ba.

*Dữ liệu.* Bộ dữ liệu `horizons-mars` chứa vị trí và vận tốc của Sao Hỏa cứ 5 ngày một lần từ ngày 1 tháng 1 năm 2019 đến ngày 1 tháng 1 năm 2025: 439 hàng, hơn ba vòng quỹ đạo một chút [@horizons2026]. Các vị trí là $x$, $y$ và $z$ tính bằng đơn vị thiên văn, từ tâm Mặt Trời, với mặt phẳng quỹ đạo của Trái Đất là mặt phẳng $xy$. Chúng lấy từ lịch thiên văn hành tinh DE441 của JPL [@park2021], vốn khớp dữ liệu theo dõi tàu vũ trụ và nhiều quan sát khác. Sai số của chúng nhỏ hơn rất nhiều so với bất cứ điều gì thí nghiệm này có thể thấy. Script `fetch.py` tải lại cùng các hàng đó và kiểm tra chúng với tệp đã lưu.

*Cách làm.* (1) Với mỗi hàng, tính $r = \sqrt{x^2 + y^2 + z^2}$ và góc $\theta$ của điểm trong mặt phẳng $xy$, $\theta = \mathrm{atan2}(y, x)$. (2) Theo @eq:orbit, $1/r = (1 + e\cos(\theta - \varpi))/p$. Khai triển cosin:
$$ \frac{1}{r} = C_0 + C_1\cos\theta + C_2\sin\theta, \qquad C_0 = \frac{1}{p}, \quad C_1 = \frac{e\cos\varpi}{p}, \quad C_2 = \frac{e\sin\varpi}{p}. $$
Biểu thức này tuyến tính theo $C_0$, $C_1$ và $C_2$, nên một phép khớp bình phương tối thiểu tìm ra chúng trong một bước, như hàm LINEST của một bảng tính. Khi đó $p = 1/C_0$, $e = p\sqrt{C_1^2 + C_2^2}$, $\varpi = \mathrm{atan2}(C_2, C_1)$ và $a = p/(1 - e^2)$. (3) Khớp riêng từng vòng quỹ đạo 687 ngày trong ba vòng. Độ phân tán của ba kết quả là độ bất định. (4) Với mỗi bước 5 ngày, tính diện tích tam giác giữa hai vị trí, $\tfrac12 \lvert \mathbf{r}_i \times \mathbf{r}_{i+1} \rvert$.

*Kết quả.* @fig:mars-fit cho thấy phép khớp. Toàn bộ dữ liệu cho $p = 1{,}510\,40\ \mathrm{au}$, $e = 0{,}093\,40$, $\varpi = 336{,}16^\circ$ và $a = 1{,}523\,69\ \mathrm{au}$. Ba vòng quỹ đạo cho $a = 1{,}523\,692\,5$, $1{,}523\,691\,2$ và $1{,}523\,694\,8\ \mathrm{au}$, và $e = 0{,}093\,42$, $0{,}093\,42$ và $0{,}093\,35$. Vậy
$$ a = 1.523\,69 \pm 0.000\,002\ \mathrm{au}, \qquad e = 0.093\,40 \pm 0.000\,04, $$
trong đó mỗi độ bất định là độ lệch chuẩn của ba vòng quỹ đạo. Điểm cận nhật ở $a(1 - e) = 1{,}381\,38\ \mathrm{au}$ và điểm viễn nhật ở $a(1 + e) = 1{,}666\,00\ \mathrm{au}$, gần với $r$ nhỏ nhất và lớn nhất trong dữ liệu.

::: figure fig:mars-fit {fig=m1-12-mars-fit width=1.0 alt="Two graphs. Left: one over r against the angle theta from 0 to 360 degrees. The dots of three orbits of Mars lie on one smooth wave, highest near 336 degrees, and a thin line through them is the fit. Right: what is left after the fit, in thousands of kilometres, against the year from 2019 to 2025. The dots follow smooth waves between about minus 18 and plus 19 thousand kilometres."}
Elip khớp với các vị trí của Sao Hỏa từ JPL Horizons, cứ 5 ngày một lần từ 2019 đến 2025 [@park2021; @horizons2026]. (a) $1/r$ theo góc $\theta$. 439 điểm của ba vòng quỹ đạo nằm trên một đường cong, đường khớp $C_0 + C_1\cos\theta + C_2\sin\theta$. (b) Phần còn lại: $r$ đo được trừ $r$ của đường khớp, tính bằng nghìn kilômét, theo ngày. Các điểm theo những sóng trơn đến 19 000 km, nhỏ hơn một phần 10 000 của $r$.
:::

*So sánh.* Elip khớp các vị trí với phần dư căn quân phương $9200\ \mathrm{km}$, 4 phần 100 000 của $r$. Phần dư không ngẫu nhiên. Chúng theo những sóng trơn, vì các hành tinh khác, lớn nhất là Sao Mộc, kéo Sao Hỏa, và quỹ đạo của nó không đúng là một elip. Đây là lí do ba vòng quỹ đạo lệch nhau một chút, và vì sao độ phân tán giữa chúng là một độ bất định tốt hơn sai số mà phép khớp bình phương tối thiểu cho với một tập điểm. Định luật diện tích đúng: diện tích quét trong mỗi 5 ngày như nhau đến 7 phần 100 000, trong khi tốc độ của Sao Hỏa thay đổi 21 phần trăm. Định luật thứ ba ở dạng tỉ số của @ex:mars-period cho $T = 365{,}256\ \mathrm{d} \times a^{3/2} = 686{,}98\ \mathrm{d}$, chu kì mà Mục 12.1 đã đo.

Hai lựa chọn trong cách làm có ảnh hưởng. Nếu bạn bỏ $z$ và dùng khoảng cách trong mặt phẳng $xy$, $a$ ra nhỏ hơn $0{,}0004\ \mathrm{au}$, gấp 200 lần độ bất định, vì quỹ đạo của Sao Hỏa nghiêng $1{,}85^\circ$ so với mặt phẳng đó. Nếu bạn đo $\theta$ trong mặt phẳng quỹ đạo thay vì mặt phẳng $xy$, $a$ thay đổi $0{,}000\,003\ \mathrm{au}$ và $e$ thay đổi $0{,}000\,01$, cỡ các độ bất định. Lựa chọn nào trong hai là một sai số thật, và lựa chọn nào chỉ là một thay đổi nhỏ của mô hình?
:::
