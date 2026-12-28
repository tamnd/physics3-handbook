---
title: Ba chiều và mômen động lượng
source: content/Q2-quantum-mechanics/07-three-dimensions-and-angular-momentum/index.md
source_hash: "75ef6701"
translator: agent
reviewed_by: ""
---

::: figure fig:agm-opening {fig=q2-07-opening width=1}
Các vạch vô tuyến của khí cacbon monoxit lạnh. Mỗi vạch đỏ đứng ở một tần số đo được [@pickett1998]. Con số phía trên là tần số ấy chia cho tần số đầu tiên. Bên dưới: phân tử, gồm một nguyên tử cacbon và một nguyên tử oxi, quay nhào lộn.
:::

Giữa các vì sao có những đám mây tối đen đối với mắt. Khí trong đó lạnh đến mức không phát ra chút ánh sáng nhìn thấy nào. Năm 1970, ba nhà vật lí hướng một kính thiên văn vô tuyến vào một nơi như thế, gần tinh vân lớn trong chòm Lạp Hộ. Kính đặt trên đỉnh Kitt Peak ở Arizona, và ba người ấy là Robert Wilson, Keith Jefferts và Arno Penzias. Họ tìm thấy một vạch vô tuyến mạnh ở $\qty{115.27}{GHz}$ [@wilson1970].

Vạch ấy là của cacbon monoxit, CO. Phân tử này là một quả tạ nhỏ, một đầu là nguyên tử cacbon, đầu kia là nguyên tử oxi. Nó còn nhiều vạch nữa, và @fig:agm-opening vẽ chín vạch đầu. Hãy chia mỗi tần số cho tần số đầu tiên. Bạn được 2,000; 3,000; 4,000; 4,999, cứ thế tiếp. Các vạch đứng gần như đúng ở những bội số nguyên.

Phân tử làm gì khi nó phát ra một vạch như thế? Đó không thể là bước nhảy của một electron, vì photon này yếu hơn thế nhiều. Nó chỉ có $\qty{0.477}{meV}$. Đó cũng không phải là dao động. Một bậc dao động của phân tử này cần $\qty{0.266}{eV}$, gấp 557 lần (@tbl:qho-levels). Có một chuyện chậm hơn đang diễn ra: phân tử quay. Khi phát ra một photon, nó quay chậm lại.

Một bánh xe có thể quay với tốc độ bất kì. Một phân tử thì hình như chỉ có một danh sách ngắn, và danh sách ấy có quy luật. Quy luật này cho ta biết nhiều hơn bạn tưởng. Năng lượng của một vật quay là bình phương mômen động lượng chia cho $2I$ (@eq:rotational-kinetic-energy). Trong quy tắc của Bohr cho nguyên tử, mômen động lượng là một số nguyên $l$ nhân với $\hbar$. Khi đó các năng lượng tỉ lệ với $l^2$, tức là 0, 1, 4, 9, 16. Các bậc giữa chúng là 1, 3, 5, 7, và đó phải là tỉ số của các vạch. Kính thiên văn thì lại thấy 1, 2, 3, 4, @fig:agm-two-ladders.

::: figure fig:agm-two-ladders {fig=q2-07-two-ladders width=1}
Danh sách năng lượng nào khớp với các vạch? (a) Nếu mômen động lượng là $l\hbar$, các năng lượng sẽ là 0, 1, 4, 9 và 16 đơn vị. Các bậc sẽ cho các vạch ở 1, 3, 5 và 7. (b) Các năng lượng 0, 2, 6, 12 và 20 cho các bậc 2, 4, 6 và 8. Tỉ số của chúng là 1, 2, 3 và 4, đúng như đo được.
:::

Bây giờ hãy đi ngược lại. Các bậc có tỉ số 1, 2, 3, 4 ứng với các năng lượng 0, 2, 6, 12, 20. Đó là các số $0 \times 1$, $1 \times 2$, $2 \times 3$, $3 \times 4$, $4 \times 5$. Vậy bình phương mômen động lượng không phải là $l^2$ mà là $l(l+1)$, tính theo đơn vị $\hbar^2$. Q1 đã dùng quy tắc này mà không nói lí do. "Cộng một" ở đâu ra? Bạn sẽ tìm thấy câu trả lời trong chương này, với vỏn vẹn ba giao hoán tử và một cái thang.

Trước hết ta cần chỗ rộng hơn. Phân tử quay trong không gian, mà mọi hàm sóng của ta cho đến giờ đều sống trên một đường thẳng. Mục 1 đặt một hạt vào chiếc hộp có ba cạnh (@sec:agm-box). Ở đó bạn gặp những trạng thái khác nhau có cùng năng lượng, và học cách đếm trạng thái lên đến hàng tỉ. Mục 2 biến ba thành phần của mômen động lượng thành toán tử, và thấy rằng chúng không giao hoán (@sec:agm-operators). Mục 3 leo từ trạng thái này sang trạng thái kế tiếp cho đến khi hết thang, rồi đọc ra $l(l+1)$ từ bậc cuối (@sec:agm-ladder). Mục 4 trở về với hàm sóng, lần này theo các góc, và cho thấy vì sao một phân tử không dùng các số nửa nguyên (@sec:agm-angles).

Sau đó là những bức hình. Mục 5 vẽ các hàm cho từng hướng, tức là các hàm điều hoà cầu (@sec:agm-harmonics). Mục 6 hỏi về khoảng cách, và biến một bài toán trong không gian thành một bài toán trên đường thẳng (@sec:agm-radial). Mục 7 trở lại với kính thiên văn, dùng nó để đo một liên kết và lấy nhiệt độ của một đám mây (@sec:agm-molecule). Mục 8 cộng các trạng thái, làm nghiêng trục, và cho một chùm đi qua hai nam châm (@sec:agm-sum). Trong bài thực hành, bạn tìm ra độ cứng của một phân tử từ mười bốn vạch vô tuyến (@sec:agm-carbon-monoxide-lab).

## Mục tiêu

Học xong chương này, bạn có thể:

- viết phương trình Schrödinger trong ba chiều, và tách nó ra khi chiếc hộp cho phép;
- lập danh sách các mức của một hình lập phương, nói được bao nhiêu trạng thái có chung mỗi mức và vì sao;
- ước lượng số trạng thái nằm dưới một năng lượng cho trước;
- viết các toán tử cho các thành phần của mômen động lượng, và tính các giao hoán tử của chúng;
- dùng hai phép quay nhỏ để giải thích vì sao các toán tử ấy không giao hoán;
- nói được những phần nào của mômen động lượng có thể cùng xác định;
- dùng một cái thang để tìm ra các giá trị $l(l+1)\hbar^2$ và $m_l\hbar$;
- tìm các xác suất cho một thành phần không xác định;
- dùng hai góc $\theta$ và $\phi$, và nói được vì sao $m_l$ là số nguyên đối với một hạt trong không gian;
- phác hoạ các hàm điều hoà cầu đến $l = 2$, và nhìn các nút của chúng mà tìm ra $l$, $|m_l|$ và tính chẵn lẻ;
- viết phương trình cho khoảng cách, và giải thích hàng rào li tâm;
- tìm độ dài của một liên kết từ một vạch vô tuyến, và nhiệt độ của một chất khí từ hai vạch;
- nói được ánh sáng có thể gây ra những bước nhảy nào trong một phân tử đang quay, và vì sao;
- tìm các xác suất phía sau một nam châm nghiêng khi $l = 1$.

## Kiến thức cần có

Từ Chương 2, bạn cần chiếc hộp (@eq:sst-box), và từ Chương 4 là cái thang với hai toán tử của nó (@eq:qho-step). Từ M1, bạn cần khối lượng rút gọn (@eq:reduced-mass) và thế năng hiệu dụng (@eq:effective-potential). Chương 6 là chương cần nhất: các quy tắc cho giao hoán tử (@eq:cmt-rules, @eq:cmt-product), các trạng thái chung (@thm:cmt-common) và giới hạn cho hai độ tản (@thm:cmt-robertson). Từ cơ học, bạn cần mômen động lượng của một hạt (@eq:angular-momentum). Đạo hàm riêng và các góc trên mặt cầu có trong math3:N2.

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn sẽ kiểm tra lại chúng trong chương.

1. Một electron ở trong một hình lập phương. Mức thấp nhất có một trạng thái. Có bao nhiêu trạng thái khác nhau mang năng lượng của mức thứ hai?
2. Bạn làm hình lập phương dài thêm một chút theo một phương. Những trạng thái vốn có chung một mức sẽ ra sao?
3. Lấy một quyển sách. Xoay nó $10°$ quanh cạnh dài, rồi xoay $10°$ quanh cạnh ngắn. Bây giờ làm theo thứ tự ngược lại. Hai kết quả lệch nhau bao nhiêu: chừng $10°$, chừng $2°$, hay không lệch?
4. Cả ba thành phần của một mômen động lượng có thể cùng xác định một lúc không?
5. Một thành phần của mômen động lượng có giá trị lớn nhất có thể, là $2\hbar$. Độ dài của cả mũi tên có phải cũng là $2\hbar$ không?
6. Một phân tử có $l = 1$, một phân tử khác cùng loại có $l = 2$. Năng lượng quay của phân tử thứ hai lớn gấp mấy lần: hai, ba hay bốn?
7. Thành phần theo $z$ chắc chắn bằng $\hbar$, và $l = 1$. Có người đo thành phần theo $x$. Những kết quả nào có thể hiện ra?
8. Một electron chạy quanh một vòng tròn. Vì sao trên đó chỉ vừa một số nguyên lần sóng?
9. Một hạt chắc chắn có mômen động lượng bằng không dọc theo $z$, và $l = 1$. Bạn hay gặp nó nhất ở hướng nào: dọc theo $z$, hay vuông góc với $z$?
10. Một phân tử quay nhanh hơn. Liên kết của nó có dài ra không, và bạn có nhận ra được điều đó không?
