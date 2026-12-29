---
title: Các ghi chép của Galileo về các mặt trăng của Sao Mộc
source: content/F7-history-of-physics-to-1945/02-the-new-astronomy/03-nas-moons.md
source_hash: "157e5ede"
translator: agent
reviewed_by: ""
---

Galileo Galilei in cuốn *Sidereus nuncius* tại Venezia năm 1610. Trang nhan đề gọi ông là nhà toán học công của trường đại học Padova [@galilei1892, p. 53]. Chúng tôi đọc nó trong ấn bản quốc gia của Favaro [@galilei1892]. A1 đặt những đêm quan sát đầu tiên của ông trong tháng 1 bên cạnh các vị trí do JPL Horizons tính, và dùng các mặt trăng để cân Sao Mộc (@sec:kep-jupiter-lab). Mục này đọc mọi con số của ông, từ ngày 12 tháng 1 đến ngày 2 tháng 3, như một bộ dữ liệu. Nó hỏi mặt trăng ngoài cùng có chu kì bao nhiêu trong chính các số đo của Galileo.

## Galileo đã đo như thế nào

Trước hết, Galileo chỉ cho người quan sát cách kiểm tra một kính thiên văn. Kính phải làm cho vật trông gần hơn ít nhất hai mươi lần. Để kiểm tra, hãy cắt hai hình tròn hoặc hai hình vuông bằng giấy, một hình có diện tích lớn gấp 400 lần hình kia, tức là rộng gấp 20 lần. Gắn cả hai lên tường và nhìn chúng từ xa. Nhìn hình nhỏ qua kính bằng một mắt, và nhìn hình lớn bằng mắt kia. Nếu hai hình trông to bằng nhau, kính phóng đại đúng như cần [@galilei1892, p. 61].

Rồi ông giải thích cách đo một góc nhỏ. Không có các thấu kính, mắt ở E sẽ thấy một vật FG theo các đường thẳng. Có các thấu kính, các tia bị bẻ cong và chỉ thu vào một phần HI. "Từ tỉ số giữa khoảng cách EH và đoạn HI", góc ở mắt "được tìm bằng một bảng sin" [@galilei1892, p. 62], bản dịch của chúng tôi. Góc ấy chỉ chứa vài phút. Các tấm có lỗ lớn hơn hoặc nhỏ hơn, đặt trước thấu kính phía trước, tạo ra những góc nhiều phút hơn hoặc ít phút hơn. Với chúng, có thể đo khoảng cách giữa các ngôi sao cách nhau vài phút "không sai đến một hay hai phút" [@galilei1892, p. 62], bản dịch của chúng tôi.

Ông đo các mặt trăng "bằng phương pháp đã giải thích ở trên" [@galilei1892, p. 81], bản dịch của chúng tôi. Ông cũng ghi lại giờ, vì các mặt trăng chuyển động nhanh đến mức "phần lớn cũng có thể nắm được cả những khác biệt theo giờ" [@galilei1892, p. 81], bản dịch của chúng tôi. Giờ được đếm từ lúc Mặt Trời lặn, "hora ab occasu" [@galilei1892, p. 83].

## Bộ dữ liệu

Bộ dữ liệu `sidereus-1610` chứa các khoảng cách của Galileo, gõ lại từ văn bản của Favaro theo từng đêm [@galilei1892, pp. 81 to 94]. Nó có 59 lần quan sát với 158 khoảng cách. Với mỗi ngôi sao nhỏ, Galileo cho phía của nó, đông hay tây, và khoảng cách của nó bằng phút và giây cung. Khi thì khoảng cách tính từ Sao Mộc, khi thì tính từ ngôi sao kế bên. Chương trình cộng dồn mỗi chuỗi để có khoảng cách đến Sao Mộc. Bốn đêm của tháng 1 không có khoảng cách và bị bỏ ra. @fig:nas-nights vẽ lại các quan sát của ông từ ngày 15 tháng 1 đến ngày 4 tháng 2 theo cách trình bày trong sách của ông, với phía đông ở bên trái.

::: figure fig:nas-nights {fig=f7-02-nights width=0.8}
Các quan sát của Galileo từ ngày 15 tháng 1 đến ngày 4 tháng 2 năm 1610, mỗi đêm một hàng, vẽ lại từ các khoảng cách mà ông in [@galilei1892, pp. 82 to 88]. Phía đông ở bên trái, như trong các hình vẽ của ông. Màu nhấn: các ngôi sao cách Sao Mộc từ 9′ trở lên, được coi là mặt trăng ngoài cùng. Ở những đêm Galileo cho hai lần quan sát, lần đầu tiên có ghi giờ được vẽ.
:::

Thời gian cần một bước hiện đại. Giờ sau lúc Mặt Trời lặn được đổi thành một thời điểm theo UT nhờ giờ Mặt Trời lặn ở Padova, tính theo các phương pháp của Meeus [@meeus1998, ch. 15, 25 and 28]. Ngày 12 tháng 1 năm 1610, Mặt Trời lặn ở đó lúc 15,876 h UT. Vậy "giờ đầu tiên của đêm" của Galileo tối hôm ấy là 16,876 h UT.

Có một ngôi sao dễ theo dõi. Khoảng cách lớn nhất của Galileo trong cả bộ là 14′, và trong mọi lần quan sát, ngôi sao thứ hai tính từ Sao Mộc cách nó không quá 8′. Vậy một ngôi sao cách từ 9′ trở lên là mặt trăng ngoài cùng, nếu các mặt trăng giữ những khoảng cách lớn nhất cố định. Theo điều kiện này, có 27 khoảng cách đạt, ở các giờ mà Galileo cho. Chúng tôi kiểm tra lựa chọn này với JPL Horizons [@horizons2026]. Trong cả 27 trường hợp, Callisto, mặt trăng ngoài cùng, ở cùng phía của Sao Mộc và cách nó hơn 4′.

## Một chu kì từ các con số của ông

Một mặt trăng trên một vòng tròn nhìn nghiêng từ mép lắc qua lắc lại như một hàm sin (A1, @sec:kep-jupiter-lab). Gọi $x$ là khoảng cách của nó về phía đông Sao Mộc tính bằng phút cung, $t$ là thời gian tính bằng ngày, và $T$ là chu kì. Khi đó
$$
x = A\sin\frac{2\pi t}{T} + B\cos\frac{2\pi t}{T},
$$ {#eq:nas-elongation}
trong đó $A$ và $B$ quyết định độ lớn và pha của dao động. Biên độ là $\sqrt{A^2 + B^2}$. Mô hình đúng nếu quỹ đạo là một vòng tròn nhìn từ mép và khoảng cách từ Trái Đất đến Sao Mộc không đổi.

Với $T$ cố định, mô hình tuyến tính theo $A$ và $B$, nên phương pháp bình phương tối thiểu tìm ra chúng trực tiếp (F2, @sec:lsq-least-squares). Chương trình thử các giá trị của $T$ từ 12 đến 22 ngày, với bước 0,001 ngày. Nó giữ giá trị có tổng bình phương nhỏ nhất. Theo $T$, mô hình không tuyến tính, nên độ bất định của nó lấy từ ma trận hiệp phương sai của cả ba tham số (F6, @sec:nlf-models và @sec:nlf-covariance). Ba tham số được khớp cùng nhau và sai số của chúng tương quan, nên độ bất định của $T$ phải tính đến hiệp phương sai ấy.

Phép khớp với 27 khoảng cách của Galileo cho $T = \qty{16.613}{d} \pm \qty{0.159}{d}$ và biên độ $11{,}97' \pm 0{,}30'$. Các điểm tản mát quanh đường cong với $s = 1{,}35'$. @fig:nas-outer-moon cho thấy các điểm, hàm sin đã khớp và các vị trí của Callisto từ Horizons. Cũng phép khớp ấy với Horizons, cho Callisto lúc 16 h UT mỗi đêm từ ngày 7 tháng 1 đến ngày 2 tháng 3, cho $T = \qty{16.677}{d} \pm \qty{0.021}{d}$ [@horizons2026]. Hai chu kì chênh nhau 0,06 ngày, chưa bằng một nửa độ bất định của chu kì của Galileo. Điều kiện khoảng cách không đổi chỉ đúng gần đúng. Sao Mộc cách Trái Đất 4,275 au ngày 7 tháng 1 và 5,030 au ngày 2 tháng 3 [@horizons2026]. Vậy dao động của Callisto co lại khoảng 15 phần trăm, và phép khớp cho một biên độ trung bình.

::: figure fig:nas-outer-moon {fig=f7-02-outer-moon width=1}
Mặt trăng ngoài cùng trong các con số của Galileo. Dấu rỗng: 27 khoảng cách từ 9′ trở lên của ông [@galilei1892, pp. 82 to 93]. Đường cong màu nhấn: hàm sin của @eq:nas-elongation khớp với chúng, với $T = \qty{16.613}{d}$. Đường cong đứt nét: Callisto từ JPL Horizons lúc 16 h UT [@horizons2026].
:::

Nhìn từ Trái Đất, một mặt trăng lần này qua lần khác đạt khoảng cách lớn nhất ở một phía hành tinh của nó. Ta gọi thời gian giữa hai thời điểm như thế là **chu kì ly giác**. Đó là thứ mà các con số của Galileo và phép khớp của chúng tôi đo được. Chu kì quỹ đạo của Callisto quanh Sao Mộc là 16,690 440 d [@jplsatelem2026]. Hai chu kì chỉ bằng nhau nếu đường nối từ Trái Đất đến Sao Mộc giữ một hướng cố định. Đường ấy quay chậm khi Trái Đất và Sao Mộc chuyển động, nên chu kì ly giác khác chu kì quỹ đạo một chút. Trong những tuần này, hiệu số ấy nhỏ hơn độ bất định của phép khớp với các con số của Galileo.

Galileo không cho chu kì bằng con số. Ông viết rằng ông chưa tìm ra các chu kì "vì thiếu thời gian" [@galilei1892, p. 80], bản dịch của chúng tôi. Gần cuối sách, ông nói rằng "chưa được phép thu thập các chu kì của chúng bằng con số" [@galilei1892, p. 94], bản dịch của chúng tôi. Ông cho một ước lượng bằng lời. "Hành tinh chạy trên quỹ đạo lớn nhất, với người cân nhắc cẩn thận những lần trở lại đã ghi trước đây, dường như có những lần hoàn nguyên nửa tháng một" [@galilei1892, p. 95], bản dịch của chúng tôi. Nửa tháng là khoảng 15 ngày.

::: example ex:nas-half-month (Nửa tháng?)
Dùng các dòng về mặt trăng ngoài cùng của bộ dữ liệu. Callisto ở xa về phía tây ngày 17 tháng 1 và ngày 2 tháng 2. Nó ở xa về phía đông ngày 25 tháng 1 và ngày 10 tháng 2 [@galilei1892, pp. 83 to 89]. Hãy ước lượng chu kì ly giác, và so sánh nó với "nửa tháng" của Galileo và với phép khớp.

*Ước lượng.* Từ ngày 17 tháng 1 đến ngày 2 tháng 2 là 16 ngày, và từ ngày 25 tháng 1 đến ngày 10 tháng 2 cũng là 16 ngày. Mỗi khoảng là một dao động trọn vẹn, nên $T \approx \qty{16}{d}$.

*Lời giải.* Khoảng thời gian giữa hai lần đạt khoảng cách lớn nhất ở cùng một phía cho trực tiếp chu kì. Chúng có độ bất định khoảng một ngày, vì Galileo không quan sát mọi đêm và một khoảng cách lớn nhất nằm đâu đó giữa các lần quan sát của ông. Phép khớp dùng cả 27 khoảng cách cùng một lúc, với giờ của chúng, và cho $T = \qty{16.613}{d} \pm \qty{0.159}{d}$.

*Kiểm tra.* Nửa tháng là khoảng 15,2 ngày, ngắn hơn phép khớp 1,4 ngày. Tức là khoảng gấp chín lần độ bất định của phép khớp. Vậy chính các con số của Galileo, đọc bằng phương pháp bình phương tối thiểu, cho một chu kì dài hơn ước lượng bằng lời của ông. Horizons cho $T = \qty{16.677}{d}$ [@horizons2026], nằm trong độ bất định của phép khớp.
:::

## Những phút cung quá nhỏ

Biên độ của Galileo, 11,97′, lớn hơn 9,31′ của Callisto theo Horizons. Với 27 khoảng cách đã chọn, số phút của Galileo chia cho số phút của Horizons cho một tỉ số trung bình 1,342. Các tỉ số riêng lẻ trải từ 1,11 đến 1,67. Vậy các số đọc của Galileo lớn quá, và cùng một góc chứa nhiều phút của ông hơn số phút thật. Một phút của ông nhỏ quá, giống như một cây thước có các vạch đứng quá sát nhau. @fig:nas-scale vẽ mỗi khoảng cách của Galileo theo khoảng cách của Callisto vào cùng giờ.

::: figure fig:nas-scale {fig=f7-02-scale width=0.7}
Các khoảng cách của Galileo cho mặt trăng ngoài cùng so với các khoảng cách của Callisto từ JPL Horizons vào cùng các giờ, không kể dấu [@galilei1892, pp. 82 to 93; @horizons2026]. Đường màu nhấn có tỉ số trung bình, 1,342. Mọi dấu đều nằm trên đường đứt nét của các khoảng cách bằng nhau.
:::

Một thừa số chung như thế là một sai số hệ thống. Nó không hiện ra trong độ tản mát quanh phép khớp, và nó không làm thay đổi chu kì. Giả sử mọi khoảng cách đều được nhân với cùng một thừa số $k$. Khi đó $A$ và $B$ đã khớp được nhân với $k$, tổng bình phương được nhân với $k^2$, và giá trị $T$ tốt nhất vẫn ở chỗ cũ. Điều kiện là thừa số ấy như nhau trong mọi đêm. Một sai số trong góc của một tấm lỗ của Galileo sẽ tác động theo cách này. Nhưng văn bản của ông không cho phép ta nói ông đã dùng những tấm nào. F2 bàn về các sai số như thế một cách tổng quát (@sec:sys-what).

Phần còn lại sau phép khớp là độ tản mát 1,35′. Galileo nêu cho phương pháp của mình một sai số "một hay hai phút" [@galilei1892, p. 62]. Độ tản mát gồm các sai số đọc của ông, giờ của ông và sự thay đổi khoảng cách đến Sao Mộc qua các tuần. Dù vậy, nó vẫn phù hợp với điều ông nêu.

::: check chk:nas-moons
1. Vì sao có thể coi một ngôi sao cách Sao Mộc từ 9′ trở lên là mặt trăng ngoài cùng trong bộ dữ liệu của Galileo? Hãy nêu điều kiện.
2. Nếu mọi khoảng cách của Galileo đều lớn quá 34 phần trăm, kết quả nào của phép khớp sẽ thay đổi, và kết quả nào thì không?
3. Vì sao chu kì ly giác của một mặt trăng của Sao Mộc khác chu kì quỹ đạo của nó một chút?
:::
