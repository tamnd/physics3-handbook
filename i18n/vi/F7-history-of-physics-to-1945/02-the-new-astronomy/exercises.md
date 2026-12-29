---
title: Bài tập
source: content/F7-history-of-physics-to-1945/02-the-new-astronomy/exercises.md
source_hash: "8cdcb0df"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 dùng một ý của một mục, còn bài tập mức 2 kết hợp hai hoặc ba ý. Bài tập mức 3 đòi hỏi bạn tự lập kế hoạch giải. Các góc tính bằng độ và phút cung, và các khoảng cách của Kepler tính bằng phần của một bán kính 100 000, trừ khi bài tập nói khác. Lời giải nằm ở cuối chương.

## Ba hệ thế giới và một sao chổi

::: exercise exr:nas-equant (Điểm đẳng tốc đặt hành tinh ở đâu) {level=1 kind=computation}
Một hành tinh chuyển động trên một vòng tròn bán kính 1 với tâm $C$ ở gốc tọa độ. Trái Đất ở $(-0{,}1;\ 0)$ và điểm đẳng tốc $Q$ ở $(0{,}1;\ 0)$, như trong @fig:exr-nas-equant. Đường nối từ $Q$ đến hành tinh $P$ đã quay $90°$ tính từ chiều dương của trục $x$. (a) Tìm tọa độ của $P$. (b) Tìm góc của $P$ tính từ chiều dương của trục $x$ khi nhìn từ $C$ và khi nhìn từ Trái Đất. (c) Một chuyển động đều quanh $C$ sẽ quay được $90°$ trong cùng thời gian đó. Nhìn từ Trái Đất, hành tinh ở trước hay sau điểm ấy?
:::

::: figure fig:exr-nas-equant {fig=f7-02-exr-equant width=0.5}
Một điểm đẳng tốc với $e = 0{,}1$. Đường nối từ $Q$ đã quay $90°$ và gặp vòng tròn tại $P$.
:::

::: exercise exr:nas-frames (Sao Hỏa trong hai hệ quy chiếu) {level=2 kind=derivation}
Coi quỹ đạo của Trái Đất và của Sao Hỏa quanh Mặt Trời là các vòng tròn bán kính 1 au và 1,52 au trong cùng một mặt phẳng. (a) Viết vị trí của Sao Hỏa nhìn từ Trái Đất trong hệ quy chiếu của Copernicus và trong hệ quy chiếu của Tycho. Chứng minh rằng chúng là cùng một vectơ. (b) Tìm khoảng cách nhỏ nhất và lớn nhất từ Trái Đất đến Sao Hỏa. (c) Trong hệ quy chiếu của Tycho, Mặt Trời đi quanh Trái Đất trên một vòng tròn bán kính 1 au. Sao Hỏa đi quanh Mặt Trời trên một vòng tròn bán kính 1,52 au, như trong @fig:exr-nas-frames. Chứng minh rằng vòng tròn của Sao Hỏa, vẽ quanh Mặt Trời tại một thời điểm, phải cắt vòng tròn của Mặt Trời.
:::

::: figure fig:exr-nas-frames {fig=f7-02-exr-frames width=0.63}
Hệ quy chiếu của Tycho: Mặt Trời trên một vòng tròn 1 au quanh Trái Đất, và Sao Hỏa trên một vòng tròn 1,52 au quanh Mặt Trời. Không ứng với một ngày cụ thể nào.
:::

::: exercise exr:nas-moon-parallax (Thị sai ở Mặt Trăng) {level=1 kind=computation}
Tycho đặt mặt trong của mặt cầu Mặt Trăng ở 52 bán kính Trái Đất [@brahe1922, p. 98]. (a) Dùng @eq:nas-daily-parallax để tìm thị sai của một vật ở 52 bán kính nằm trên chân trời, nơi $z = 90°$. (b) Làm như vậy cho 300 bán kính. (c) Tycho tìm được thị sai theo độ cao là 57′36″ ở 52 bán kính cho lần quan sát thứ nhất ngày 23 tháng 11 năm 1577, và 10′ ở 300 bán kính [@brahe1922, pp. 100 and 105]. Tìm góc thiên đỉnh $z$ mà mỗi giá trị ngụ ý, và so sánh hai góc ấy.
:::

::: exercise exr:nas-upper-air (Một sao chổi trong vùng trên của không khí) {level=2 kind=estimation}
Phái Tiêu dao đặt các sao chổi trong vùng trên của không khí [@brahe1922, p. 95]. Giả sử, một cách hào phóng, rằng sao chổi năm 1577 cách tâm Trái Đất 10 bán kính. (a) Dùng quy tắc của @ex:nas-comet-distance để ước lượng thị sai đã kìm nó lại bao nhiêu trong ba giờ của Tycho. (b) So sánh với giá trị quan sát 3′12″ của ông. (c) Quy tắc $\pi \propto 1/d$ cần $d \gg R$. Trong @fig:exr-nas-parallax, hãy tìm $\pi$ với $z = 90°$ và $d = 10\,R$ từ @eq:nas-daily-parallax và từ dạng góc nhỏ, rồi nói xem điều kiện ấy có quan trọng ở đây không.
:::

::: figure fig:exr-nas-parallax {fig=f7-02-exr-parallax width=0.63}
Thị sai ngày. Nhìn từ người quan sát, vật $B$ bị dịch đi so với các ngôi sao xa một góc $\pi$, so với hướng của nó nhìn từ tâm $O$.
:::

## Kepler và tám phút cung

::: exercise exr:nas-signs-mars (Đọc bảng của Kepler) {level=1 kind=computation}
Dùng @tbl:nas-oppositions. (a) Viết hoàng kinh của các lần xung đối I và V bằng độ tính từ Bạch Dương 0°. (b) Viết các hoàng kinh trung bình của chúng bằng độ. (c) Tìm hoàng kinh thực trừ hoàng kinh trung bình cho mỗi lần, và nói lần nào vượt lên trước vị trí trung bình của nó.
:::

::: exercise exr:nas-mean-motion (Chu kì của Sao Hỏa từ hai dòng) {level=2 kind=data}
Các lần xung đối I và XII của @tbl:nas-oppositions cách nhau 8 531 ngày, tính từ đầu mỗi ngày Julius. (a) Kiểm tra số ngày ấy. (b) Giữa hai lần, Sao Hỏa đã quay khoảng bao nhiêu vòng? Dùng các hoàng kinh trung bình để tìm góc chính xác. (c) Tìm chu kì của Sao Hỏa. (d) Bảng cũng cho giờ của hai lần xung đối. Hãy cộng chúng vào số ngày và tìm lại chu kì.
:::

::: exercise exr:nas-inequality (Sự lắc lư của Sao Hỏa quanh vị trí trung bình) {level=2 kind=data}
@fig:exr-nas-inequality vẽ hoàng kinh thực trừ hoàng kinh trung bình của mười hai lần xung đối trong @tbl:nas-oppositions theo hoàng kinh trung bình. Với một tâm sai $e$ nhỏ, hiệu số này gần bằng $2e \sin(L - L_\mathrm{p})$ tính bằng radian. Ở đây $L$ là hoàng kinh trung bình và $L_\mathrm{p}$ là hoàng kinh của điểm cận nhật. (a) Đọc biên độ từ hình và ước lượng $e$. (b) Đường cong cắt qua số không theo chiều đi lên ở đâu? Đó là điểm cận nhật, điểm của quỹ đạo gần Mặt Trời nhất. Tìm điểm viễn nhật và so sánh với 148°44′ của Kepler cho năm 1582 [@kepler1860, p. 253]. (c) So sánh $e$ của bạn với 0,09264 của Kepler [@kepler1860, p. 328].
:::

::: figure fig:exr-nas-inequality {fig=f7-02-exr-inequality width=0.84}
Hoàng kinh thực trừ hoàng kinh trung bình cho mười hai lần xung đối của Sao Hỏa [@kepler1860, p. 241]. Dấu rỗng: các con số của Kepler. Đường cong màu nhấn: một hàm sin khớp bằng phương pháp bình phương tối thiểu, với biên độ 10,40°.
:::

::: exercise exr:nas-lunula-modern (Hình lưỡi liềm và độ lệch tâm) {level=1 kind=computation}
Lấy tâm sai hiện đại của Sao Hỏa, $e = 0{,}0934$ (M1, @sec:keplers-laws). (a) Tìm bề rộng của hình lưỡi liềm, $1 - b/a$, theo phần của 100 000. (b) Tìm khoảng cách từ Mặt Trời đến tâm, $ae$, theo cùng đơn vị phần ấy. (c) Độ lệch tâm lớn gấp bao nhiêu lần hình lưỡi liềm? Vì sao độ lệch tâm của Mặt Trời là cái dễ thấy hơn trong hai cái khi quan sát hướng?
:::

::: exercise exr:nas-other-planets (Nhỏ hơn ở các hành tinh khác) {level=3 kind=estimation}
Kepler viết rằng sai số của tâm sai chia đôi là 8′ ở Sao Hỏa, "vậy ở các hành tinh khác thì nhỏ hơn" [@kepler1860, p. 258]. Lấy các tâm sai 0,0934 cho Sao Hỏa, 0,0484 cho Sao Mộc, 0,0539 cho Sao Thổ và 0,0068 cho Sao Kim [@standish2026]. Ước lượng sai số lớn nhất của một vòng tròn chia đôi cho Sao Mộc, Sao Thổ và Sao Kim. Các quan sát của Tycho, chính xác đến khoảng 2′, có thể cho thấy sai số ấy ở hành tinh nào trong số đó không?
:::

::: exercise exr:nas-quote (Tám phút cung đã làm gì) {level=1 kind=context}
Một học sinh viết: "Với tám phút cung, Kepler đã chứng tỏ rằng quỹ đạo của Sao Hỏa là một elip." (a) Theo trang 258 của Kepler, tám phút cung đã loại bỏ vòng tròn nào? (b) Elip xuất hiện ở đâu trong cuốn sách, và từ lập luận nào? (c) Viết lại câu ấy sao cho nó không nói nhiều hơn văn bản của Kepler.
:::

## Các ghi chép của Galileo về các mặt trăng của Sao Mộc

::: exercise exr:nas-sunset (Giờ đầu tiên của đêm) {level=1 kind=computation}
Ngày 12 tháng 1 năm 1610, Mặt Trời lặn ở Padova lúc 15,876 h UT, và Galileo quan sát vào giờ đầu tiên của đêm. Padova ở kinh độ 11,877° Đ. (a) Tìm thời điểm quan sát theo UT. (b) Tìm nó theo giờ trung bình địa phương, ở đó mỗi độ kinh đông cộng thêm 4 phút, như trong @fig:exr-nas-sunset. (c) Đến ngày 2 tháng 3, Mặt Trời lặn lúc 17,017 h UT. Cùng "giờ đầu tiên" ấy dời đi bao nhiêu theo UT? Callisto có thể dịch đi bao xa trong khoảng thời gian đó, với dao động 9,31′ và chu kì 16,68 ngày?
:::

::: figure fig:exr-nas-sunset {fig=f7-02-exr-sunset width=0.8}
Buổi tối ngày 12 tháng 1 năm 1610 ở Padova. Giờ Mặt Trời lặn được tính theo các phương pháp của Meeus [@meeus1998, ch. 15, 25 and 28].
:::

::: exercise exr:nas-two-maxima (Nửa dao động) {level=1 kind=estimation}
Trong các con số của Galileo, Callisto ở xa về phía đông ngày 25 tháng 1 và ở xa về phía tây ngày 2 tháng 2. Nó lại ở xa về phía đông ngày 10 tháng 2 và ở xa về phía tây ngày 17 và 18 tháng 2 [@galilei1892, pp. 86 to 91]. Một khoảng cách lớn nhất về phía đông và khoảng cách lớn nhất kế tiếp về phía tây cách nhau nửa chu kì. Hãy ước lượng chu kì từ mỗi cặp.
:::

::: exercise exr:nas-scale (Một thừa số chung) {level=2 kind=derivation}
Viết tổng bình phương của phép khớp @eq:nas-elongation là $S(A, B, T) = \sum_i \bigl(x_i - A\sin(2\pi t_i/T) - B\cos(2\pi t_i/T)\bigr)^2$. (a) Mọi $x_i$ được nhân với cùng một thừa số $k$. Chứng minh rằng $S(kA, kB, T)$ của dữ liệu mới bằng $k^2 S(A, B, T)$ của dữ liệu cũ. (b) Chứng minh rằng giá trị $T$ tốt nhất không đổi, còn biên độ và độ tản mát $s$ được nhân với $k$. (c) Biên độ của Galileo là 11,97′ và tỉ số trung bình của ông so với Horizons là 1,342. Điều đó cho Callisto biên độ bao nhiêu, và nó so với 9,31′ của phép khớp với Horizons ra sao?
:::

::: exercise exr:nas-callisto-radius (Dao động của Callisto tính bằng phút) {level=2 kind=computation}
Quỹ đạo của Callisto có bán kính 1 882 700 km [@jplsatelem2026]. Ngày 31 tháng 1 năm 1610, Sao Mộc cách Trái Đất 4,5641 au, với đường kính 43,195″ [@horizons2026]. Lấy 1 au là 149 597 870,7 km. (a) Tìm khoảng cách lớn nhất từ Callisto đến Sao Mộc đêm ấy, tính bằng phút cung. (b) Viết nó theo đường kính Sao Mộc. (c) Biên độ 11,97′ của Galileo sẽ cho bán kính quỹ đạo bao nhiêu, với cùng khoảng cách đến Sao Mộc? (d) Từ ngày 7 tháng 1 đến ngày 2 tháng 3, khoảng cách đến Sao Mộc tăng từ 4,275 au lên 5,030 au [@horizons2026]. Dao động của Callisto co lại bao nhiêu phần?
:::

## Marius, cuộc tranh chấp và tên gọi

::: exercise exr:nas-calendars (Hai bộ lịch) {level=1 kind=computation}
Năm 1610, lịch Gregorius đi trước lịch Julius mười ngày (@sec:nas-marius). (a) Đêm đầu tiên của Marius là ngày 29 tháng 12 năm 1609 theo lịch Julius. Hãy cho ngày theo lịch Gregorius. (b) Đêm đầu tiên của Galileo là ngày 7 tháng 1 năm 1610 theo lịch Gregorius. Hãy cho ngày theo lịch Julius. (c) Kepler ghi lần đầu ông thấy một mặt trăng vào sáng ngày 30 tháng 8 năm 1610 "theo lịch mới" [@kepler1859, p. 510]. Hãy cho ngày ấy theo lịch cũ mà nhiều người đọc theo đạo Tin Lành của ông vẫn dùng.
:::

::: exercise exr:nas-synodic-io (Chu kì giao hội của Io) {level=1 kind=computation}
Chu kì thiên văn của Io và của Callisto là $\qty{1.769138}{d}$ và $\qty{16.689003}{d}$, và chu kì của Sao Mộc là $\qty{4332.589}{d}$ [@horizons2026]. (a) Dùng @eq:nas-synodic-moon để tìm chu kì giao hội của mỗi mặt trăng. (b) Mỗi chu kì giao hội dài hơn chu kì thiên văn bao nhiêu phút? (c) Chu kì của Io theo Marius sai khác chu kì giao hội không quá 0,1 phút (@tbl:nas-marius). Ông có thể phân biệt hai chu kì của Io không? Với Callisto thì sao?
:::

::: exercise exr:nas-modern-law (Định luật thứ ba từ hai mặt trăng theo số liệu hiện đại) {level=2 kind=data}
Khoảng cách trung bình của Io và của Callisto đến Sao Mộc là 421 769 km và 1 882 799 km, và chu kì thiên văn của chúng là $\qty{1.769138}{d}$ và $\qty{16.689003}{d}$ [@horizons2026]. (a) Tìm $k$ trong @eq:nas-third-law từ hai mặt trăng này. (b) Dự đoán chu kì của Callisto từ chu kì của Io với $k = 3/2$, và cho hiệu số tính bằng phút. (c) So độ lệch của $k$ của bạn quanh $3/2$ với độ lệch trong @ex:nas-two-moons. Điều gì tạo nên sự khác biệt?
:::

::: exercise exr:nas-lean (Các mặt trăng nghiêng bao nhiêu) {level=2 kind=estimation}
Tháng 1 năm 1610, Trái Đất ở cách mặt phẳng quỹ đạo của Callisto $1{,}99°$ về phía bắc và cách mặt phẳng quỹ đạo của Ganymede $2{,}69°$ về phía bắc. Tháng 2 năm 1614, nó ở cách mặt phẳng của Callisto $2{,}67°$ về phía nam [@horizons2026]. Lấy quỹ đạo của Callisto là 13,17 đường kính Sao Mộc và quỹ đạo của Ganymede là 7,49. (a) Khi một mặt trăng đi qua phía trước hay phía sau Sao Mộc, nó ở cách đường thẳng qua Sao Mộc bao xa về phía bắc hay phía nam, tính bằng đường kính Sao Mộc, trong mỗi trường hợp? (b) Đổi câu trả lời thứ nhất ra giây cung với đường kính $\qty{43.2}{″}$. (c) Vì sao độ nghiêng đổi dấu giữa năm 1610 và năm 1614, và vì sao điều đó làm đổ lập luận của Galileo ở @sec:nas-marius?
:::

## Những người đọc đầu tiên

::: exercise exr:nas-thirty-times (Gần hơn và lớn hơn) {level=1 kind=computation}
Kính thiên văn đầu tiên của Galileo làm vật trông "gần hơn ba lần và lớn hơn chín lần", chiếc thứ hai "lớn hơn trên sáu mươi lần", và chiếc tốt nhất "lớn hơn gần một nghìn lần, và gần hơn trên ba mươi lần" [@galilei1892, p. 61], bản dịch của chúng tôi. (a) Chứng tỏ rằng mỗi cặp số cho dụng cụ đầu tiên và dụng cụ cuối cùng là một khẳng định. (b) Chiếc thứ hai làm vật trông gần hơn bao nhiêu lần? (c) Tháng 1 năm 1610, Sao Mộc rộng $\qty{43.2}{″}$. Qua kính tốt nhất, nó trông lớn đến đâu? So nó với Mặt Trăng, rộng khoảng 31′ khi nhìn bằng mắt thường.
:::

::: exercise exr:nas-horky-night (Các đốm của Horky) {level=2 kind=data}
Lúc 19 h UT ngày 25 tháng 4 năm 1610, Sao Mộc rộng $\qty{33.9}{″}$. Io ở cách nó 84″ về phía đông, và Callisto cách 332″ về phía tây. Từ 18 h đến 21 h, khoảng cách về phía đông của Io giảm từ 91″ xuống 65″ [@horizons2026] (bộ dữ liệu `marius-1614`). (a) Viết khoảng cách của Io và của Callisto lúc 19 h theo đường kính Sao Mộc. (b) Io chuyển động nhanh đến đâu, tính bằng giây cung mỗi giờ, và về phía nào? (c) Khoảng cách lớn nhất của Io đêm ấy là 100″, và mỗi ngày nó đi thêm $203{,}4°$ trên vòng tròn của nó, theo chuyển động ngày của Marius (bộ dữ liệu `marius-1614`). Lấy khoảng cách về phía đông của nó là $100'' \cos\varphi$. Tìm $\varphi$ lúc 19 h và vị trí của Io 24 h sau đó. Horky sẽ thấy gì vào tối hôm sau nếu các đốm là các mặt trăng, và nếu chúng là các ảnh phản xạ?
:::

::: exercise exr:nas-chalk (Hình vẽ ngoài tầm mắt) {level=1 kind=context}
Kepler và Ursinus mỗi người vẽ bằng phấn lên tường điều mình thấy, ngoài tầm mắt của người kia, rồi so các hình vẽ [@kepler1859, p. 511]. (a) Quy tắc này chống lại loại sai số nào? (b) Hãy kể một sai số mà nó không bắt được, dựa vào điều Kepler nói về kính thiên văn của Tuyển hầu [@kepler1859, p. 510]. (c) Bước nào về sau trong báo cáo của Kepler chống lại loại sai số thứ hai ấy?
:::

## Thực hành: mặt trăng ngoài cùng qua ống nhòm

::: exercise exr:nas-lab-cut (Đặt ngưỡng ở đâu) {level=2 kind=estimation}
Ganymede lắc ra xa đến 7,4 đường kính Sao Mộc và Callisto đến 13,2 (@sec:nas-moons-lab). (a) Trong bản ghi mô phỏng, mỗi số đọc bằng khoảng cách thật nhân với 0,913. Khi đó Ganymede và Callisto ra xa đến đâu? Ngưỡng 8 đường kính có an toàn không? (b) Giả sử thay vào đó các số đọc của bạn lớn gấp 1,342 lần, như các phút của Galileo. Ngưỡng 8 còn an toàn không? Hãy cho khoảng các ngưỡng an toàn. (c) Galileo đặt ngưỡng ở 9′ với khoảng cách lớn nhất 14′, còn bài thực hành đặt nó ở 8 với biên độ 12,03. So hai ngưỡng theo phần của dao động.
:::

::: exercise exr:nas-lab-line (Đường thẳng quay trong bản ghi của bạn) {level=3 kind=data}
Phép khớp với bản ghi mô phỏng của @sec:nas-moons-lab cho chu kì ly giác $\qty{16.594}{d} \pm \qty{0.046}{d}$, và các con số của Galileo cho $\qty{16.613}{d} \pm \qty{0.159}{d}$. Chu kì quỹ đạo của Callisto là $\qty{16.690}{d}$ [@jplsatelem2026]. Gần lúc xung đối, đường nối từ Trái Đất đến Sao Mộc quay về phía tây với tốc độ $\omega$, tính bằng độ mỗi ngày, nên chu kì ly giác $T$ thỏa mãn $1/T = 1/T_\mathrm{orb} + \omega/360°$. (a) Tìm $\omega$ từ bản ghi mô phỏng, kèm độ bất định, và nói nó cách số không bao nhiêu sai số chuẩn. (b) Làm như thế với các con số của Galileo. (c) Horizons cho $\qty{16.598}{d}$ cho các tuần của bài thực hành. Điều đó ứng với $\omega$ nào? (d) Bản ghi của chính bạn, xử lí như trong bài thực hành, có cho thấy đường thẳng quay không?
:::
