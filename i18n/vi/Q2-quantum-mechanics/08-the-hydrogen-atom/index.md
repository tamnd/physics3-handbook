---
title: Nguyên tử hiđrô
source: content/Q2-quantum-mechanics/08-the-hydrogen-atom/index.md
source_hash: "613bb41e"
translator: agent
reviewed_by: ""
---

::: figure fig:hyd-opening {fig=q2-08-opening width=1}
Một nguyên tử hiđrô ở trạng thái thấp nhất, nhìn từ một phía. Mỗi chấm là một chỗ mà một phép đo có thể gặp electron, mỗi lần với một nguyên tử mới. Vòng tròn đỏ là quỹ đạo nhỏ nhất của Bohr, năm 1913. Bán kính của nó là $\qty{53}{pm}$.
:::

Năm 1913, Niels Bohr cho electron của nguyên tử hiđrô chạy trên những đường tròn quanh proton. Ông chỉ cho phép các đường tròn có mômen động lượng bằng một số nguyên lần $\hbar$. Kết quả là các năng lượng của @eq:bhr-energy, và chúng khớp với mọi vạch phổ mà người ta từng đo. Trước đó chưa lí thuyết nào về nguyên tử làm được như vậy.

Bây giờ hãy nhìn vào đường tròn nhỏ nhất. Mômen động lượng của nó là $1\hbar$. Nhưng một nguyên tử hiđrô thật ở trạng thái thấp nhất lại không có chút mômen động lượng nào do chuyển động quanh proton. Một chùm nguyên tử như thế cho ta thấy điều đó. Nếu $l$ bằng 1 thì nam châm sẽ tách chùm ra làm ba theo các giá trị của $m_l$, ngay cả khi không có spin (@sec:stg-spin). Thí nghiệm chỉ thấy hai chùm, và hai chùm ấy là do spin [@phipps1927]. Vậy electron hoàn toàn không đi vòng quanh proton. Mà đã không đi vòng quanh thì cái gì giữ cho electron khỏi rơi vào?

@fig:hyd-opening cho thấy câu trả lời của cơ học lượng tử. Không có đường đi nào cả. Chỉ có một đám mây tròn gồm những chỗ có thể gặp electron, dày ở giữa và thưa dần ra ngoài. Đường tròn của Bohr nằm trong đó như một cái vòng mà ai đã vẽ thêm lên tấm ảnh. Thế nhưng kích thước của nó không phải là ngẫu nhiên. Nếu bạn hỏi ở khoảng cách nào thì hay gặp electron nhất, bạn được đúng cái bán kính mà Bohr đã tính ra.

Đó là câu đố của chương này. Bức tranh năm 1913 thì sai, còn các con số của nó thì đúng. Có phải là may mắn không? Bohr phải tự tay đưa các số nguyên vào. Tháng 1 năm 1926, Erwin Schrödinger gửi đi một bài báo tìm ra cũng những năng lượng ấy bằng một cách khác [@schrodinger1926]. Ông chỉ đòi hỏi một điều: sóng phải luôn hữu hạn. Các số nguyên tự hiện ra, như ở một sợi dây được buộc chặt hai đầu.

Bây giờ bạn làm được điều ông đã làm. Chương 7 đã cho bạn các góc, nên chỉ còn lại khoảng cách. Mục 1 biến hai hạt thành một và bỏ hết các đơn vị ra khỏi phương trình (@sec:hyd-one-particle). Mục 2 xem sóng ở sát proton và ở rất xa. Nối hai đầu ấy lại, bạn có trạng thái cơ bản (@sec:hyd-ends). Mục 3 tìm mọi trạng thái còn lại bằng một chuỗi, và ở đó số nguyên $n$ xuất hiện (@sec:hyd-series). Mục 4 đếm các trạng thái của từng mức. Nó hỏi vì sao ở hiđrô có nhiều trạng thái chung một mức đến thế, còn ở natri thì không (@sec:hyd-counting). Mục 5 hỏi electron ở cách proton bao xa, và cho bốn câu trả lời cho chính một câu hỏi ấy (@sec:hyd-radial).

Sau đó bạn đem nguyên tử ra dùng. Mục 6 vẽ các trạng thái theo ba cách và nói mỗi bức hình giấu đi điều gì (@sec:hyd-orbitals). Mục 7 cho thấy năng lượng chia ra thế nào giữa lực hút và chuyển động (@sec:hyd-means). Mục 8 đi gặp họ hàng của hiđrô, từ một nguyên tử có muon đến một nguyên tử to bằng con vi khuẩn (@sec:hyd-relatives). Mục 9 hỏi về động lượng của electron và so câu trả lời với một thí nghiệm (@sec:hyd-momentum). Ở Mục 10, bạn thử các mức trên những vạch đã đo, và tìm thấy một chút dư nhỏ mà chương này không giải thích được (@sec:hyd-levels-lab).

## Mục tiêu

Học xong chương này, bạn có thể:

- biến bài toán về một electron và một proton thành bài toán về một hạt;
- viết phương trình cho khoảng cách mà không có đơn vị, và nói được một đơn vị độ dài, một đơn vị năng lượng là gì;
- giải thích vì sao electron không rơi vào proton;
- tìm các mức $-\qty{13.6}{eV}/n^2$ bằng một chuỗi phải dừng lại;
- chỉ ra rằng sóng có năng lượng không đúng thì chạy mất;
- đếm các trạng thái của một mức và tìm được $n^2$;
- nói được lực tỉ lệ với $1/r^2$ có gì đặc biệt, và vì sao natri khác hiđrô;
- phác hoạ sáu hàm đầu tiên của khoảng cách và đếm các nút của chúng;
- phân biệt mật độ tại một điểm với xác suất trong một lớp vỏ, và tìm được phần nằm bên trong một quả cầu;
- đọc $n$ và $l$ từ hình của một obitan, và nói được hình ấy giấu đi điều gì;
- dùng sự cân bằng giữa động năng và thế năng;
- tìm kích thước và các năng lượng của mọi nguyên tử gồm hai hạt;
- tính các động lượng ở trạng thái cơ bản, và nói được người ta đo chúng ra sao;
- tìm các mức từ những vạch đã đo, và đánh giá một chút dư nhỏ.

## Kiến thức cần có

Quan trọng nhất là phương trình cho khoảng cách (@eq:agm-radial) và các số $l$, $m_l$ của Chương 7 (@thm:agm-values). Từ Chương 2, bạn cần độ cong của sóng (@sec:sst-shape) và chiếc hộp (@eq:sst-box). Xác suất trong một thể tích là @eq:agm-density. Từ Q1, bạn cần các mức của Bohr (@eq:bhr-energy) và bán kính của ông (@eq:bhr-radius). Năng lượng của một electron và một proton đứng yên là năng lượng Coulomb của E1. Từ cơ học, bạn cần khối lượng rút gọn (@eq:reduced-mass) và thế năng hiệu dụng (@eq:effective-potential). Chuỗi luỹ thừa có trong math3:N1, Chương 15.

## Dự đoán

Trước khi đọc tiếp, hãy ghi lại các câu trả lời của bạn. Bạn sẽ kiểm tra chúng trong chương này.

1. Hãy hình dung một quả cầu quanh proton có bán kính bằng đường tròn đầu tiên của Bohr. Trong 100 phép đo, có bao nhiêu lần electron ở bên trong: khoảng 5, 30, 60 hay 95?
2. Proton hút electron bằng một lực càng đến gần càng mạnh. Vì sao electron không kết thúc ở trong proton?
3. Mật độ của đám mây lớn nhất ở đâu: ở tâm, trên đường tròn của Bohr, hay ở xa phía ngoài?
4. Nguyên tử đi từ mức $n = 1$ lên mức $n = 2$. Năng lượng của electron tăng hay giảm? Khoảng cách của nó đến proton tăng gấp hai, gấp bốn, hay theo cách nào khác?
5. Ở mức $n = 3$, số lượng tử mômen động lượng $l$ có thể là 0, 1 hoặc 2. Trạng thái nào trong đó có năng lượng thấp nhất?
6. Có bao nhiêu trạng thái khác nhau mang năng lượng của mức $n = 3$, nếu không tính spin?
7. Trong nguyên tử natri, một electron chuyển động bên ngoài một lõi nhỏ gồm mười electron. Trạng thái 3s nằm cao hơn 3p, thấp hơn, hay có cùng năng lượng?
8. Bạn đo động lượng của electron trong nhiều nguyên tử hiđrô, tất cả ở trạng thái cơ bản. Với mỗi thành phần trong ba thành phần, kết quả nào hay gặp nhất: số không, hay động lượng trên đường tròn của Bohr?
9. Trạng thái có $n = 2$ và $l = 0$ có một khoảng cách mà ở đó không bao giờ gặp electron. Làm sao electron đi từ phía này sang phía kia được?
