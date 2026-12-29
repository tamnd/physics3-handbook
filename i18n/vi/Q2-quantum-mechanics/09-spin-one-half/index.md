---
title: Spin một nửa
source: content/Q2-quantum-mechanics/09-spin-one-half/index.md
source_hash: "ecc9289c"
translator: agent
reviewed_by: ""
---

::: figure fig:spn-opening {fig=q2-09-opening width=1}
Một neutron trên hai con đường. (a) Một tinh thể tách sóng của mỗi neutron thành hai phần, và một nam châm làm quay spin trên một phần. Sau đó hai phần gặp lại nhau. (b) Số đếm của máy đếm thứ nhất trừ đi số đếm của máy đếm thứ hai, theo từ trường của nam châm, đo năm 1975 [@werner1975]. Các đường đứt nét là những từ trường, theo tính toán, làm neutron quay một vòng ($360°$) và hai vòng ($720°$).
:::

Hãy cầm quyển sách này và xoay nó đủ một vòng, $360°$. Nó trở lại như cũ. Nếu bạn của bạn vừa nhìn đi chỗ khác, thì không có gì cho bạn ấy biết quyển sách đã được xoay. Dường như mọi thứ trên đời đều phải như thế.

Năm 1975, hai nhóm nghiên cứu đem câu hỏi này hỏi các neutron [@rauch1975; @werner1975]. Neutron là một nam châm nhỏ, và từ trường làm nó quay. Nhìn riêng một neutron thì không thấy được là nó đã quay, nên họ dùng một mẹo. Một tinh thể tách sóng của mỗi neutron thành hai phần, @fig:spn-opening (a). Một phần đi qua từ trường và bị quay. Phần kia thì không. Rồi hai phần gặp lại nhau, và phía sau có hai máy đếm.

@fig:spn-opening (b) cho biết máy đếm thứ nhất hơn máy đếm thứ hai bao nhiêu. Khi không có từ trường, phần hơn này nhỏ nhất. Bây giờ hãy tăng từ trường cho đến khi nó làm neutron quay đúng một vòng. Nếu neutron là một quyển sách, phần hơn sẽ lại nhỏ. Thực tế nó lớn nhất. Chỉ khi neutron đã quay khoảng hai vòng, $720°$, các số đếm cũ mới trở lại.

Vậy một vòng quay trọn vẹn đã làm gì đó với neutron, và vòng thứ hai xoá điều đó đi. Thứ gì mà cần hai vòng mới trở lại như cũ? Nó không thể là một quả bóng, và hình ảnh một mũi tên cũng không đủ. Chương này dựng nên thứ ấy từng bước một. Cuối cùng, hai vòng quay sẽ tự hiện ra.

Ta bắt đầu từ một điều nhỏ. Spin một nửa cho hai câu trả lời trong một nam châm, nên trạng thái của nó là một danh sách hai số. Mục 1 tìm danh sách cho ba hướng của không gian, và ở đó số $i$ buộc phải có mặt (@sec:spn-two-numbers). Mục 2 tìm ba bảng số ứng với ba thành phần. Chúng là những ma trận nổi tiếng nhất của vật lí (@sec:spn-pauli). Mục 3 xoay trục theo hướng bất kì, và một nửa của góc xuất hiện (@sec:spn-directions). Ở Mục 4, bạn cho các nguyên tử đi qua những hàng bộ lọc, và bạn nhập lại hai chùm mà một nam châm đã tách ra (@sec:spn-filters).

Rồi spin bắt đầu chuyển động. Mục 5 đặt nó vào một từ trường. Hướng của nó chạy quanh từ trường, và bạn có thể quay spin đến bất cứ hướng nào bạn muốn (@sec:spn-field). Ở Mục 6, một phần của sóng neutron quay một vòng trọn vẹn, và dấu trừ hiện ra trong số đếm (@sec:spn-full-turn). Mục 7 đặt hai spin cạnh nhau. Có một trạng thái mà trong đó cả cặp là chắc chắn, còn từng spin thì bỏ ngỏ (@sec:spn-two-spins). Mục 8 viết spin và vị trí vào một trạng thái, rồi hỏi khi nào thì một nam châm đã đo được điều gì (@sec:spn-space-and-spin). Trong bài thực hành, bạn gỡ được hai vòng xoắn của một chiếc thắt lưng, nhưng không gỡ được một vòng (@sec:spn-belt-lab). Mục cuối tập hợp những sai lầm thường gặp (@sec:spn-misconceptions).

## Mục tiêu

Học xong chương này, bạn có thể:

- mô tả spin một nửa bằng hai biên độ, trong một cơ sở do bạn chọn;
- nói được vì sao các biên độ phải là số phức;
- tìm các ma trận Pauli từ những kết quả của một nam châm, và tính toán với chúng;
- tìm trạng thái của một spin chỉ theo một hướng cho trước, và tìm hướng ứng với một trạng thái cho trước;
- giải thích vì sao trong trạng thái chỉ có một nửa của góc;
- tính số nguyên tử ra khỏi một hàng bộ lọc bất kì;
- nói được khi nào hai chùm trả lại trạng thái cũ, và khi nào thì không;
- theo dõi một spin trong từ trường, và chọn từ trường làm nó quay một góc cho trước;
- giải thích người ta đã đo dấu trừ sau một vòng quay như thế nào;
- viết ra bốn trạng thái của hai spin, và dự đoán hai bộ lọc cho thấy gì ở mỗi góc;
- mô tả một nguyên tử bằng hai hàm sóng, và nói được một nam châm làm gì với chúng.

## Kiến thức cần có

Từ Q1, bạn cần các thí nghiệm với những nam châm nối tiếp nhau (@sec:stg-filters), và spin của electron với hai giá trị của nó (@eq:stg-sz). Từ Chương 5, bạn cần ket, tích trong và quy tắc Born (@eq:brk-born), ma trận và các giá trị riêng (@sec:brk-observables), và sáu quy tắc (@law:brk-rules). Các bước lên xuống trên cái thang có ở Chương 7 (@eq:agm-roots). Cho các mục sau, bạn cần năng lượng của một nam châm trong từ trường (@eq:mag-dipole-energy) và chuyển động của một trạng thái có hai năng lượng (@eq:brk-evolution). Bạn nên quen với số phức và với ma trận hai hàng (math3:A1, Chương 3).

## Dự đoán

Trước khi đọc tiếp, hãy ghi lại các câu trả lời của bạn. Bạn sẽ kiểm tra chúng trong chương này.

1. Các nguyên tử ra khỏi một bộ lọc với spin dọc theo $+z$. Bộ lọc tiếp theo nghiêng $60°$. Trong 100 nguyên tử, bao nhiêu nguyên tử đi qua?
2. Một spin chắc chắn chỉ theo $+z$. Thành phần của nó dọc theo $x$ bằng bao nhiêu: bằng không, hay một giá trị khác?
3. Cần bao nhiêu số thực để mô tả đầy đủ spin của một electron?
4. Có trạng thái spin nào mà câu trả lời theo hướng nào cũng bỏ ngỏ không?
5. Sau bộ lọc $+z$ là bộ lọc $-z$, và không nguyên tử nào qua được. Bạn đặt thêm vài bộ lọc vào giữa. Bạn có thể đưa qua được nhiều nhất bao nhiêu phần số nguyên tử?
6. Các nguyên tử có spin dọc theo $+z$ đi vào một nam châm tách chúng thành $+x$ và $-x$. Một nam châm thứ hai nhập hai chùm lại, và không ai nhìn. Sau đó, trong 100 nguyên tử, có bao nhiêu nguyên tử có spin dọc theo $-z$?
7. Bạn quay một spin đi $360°$. Trạng thái của nó có như trước không?
8. Kim la bàn quay cho đến khi nó chỉ dọc theo từ trường. Một electron có spin vuông góc với từ trường. Nó có làm như vậy không?
9. Spin toàn phần của hai hạt chắc chắn bằng không. Bạn đo một hạt dọc theo $x$. Trước khi đo, bạn biết gì về kết quả? Sau khi đo, bạn biết gì về hạt kia?
10. Bạn xoắn một chiếc thắt lưng đủ hai vòng. Hai đầu của nó được di chuyển, nhưng không được quay. Bạn có làm cho thắt lưng phẳng lại được không?
