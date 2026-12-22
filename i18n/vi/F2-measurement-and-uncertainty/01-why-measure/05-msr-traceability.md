---
title: Liên kết chuẩn đo lường
source: content/F2-measurement-and-uncertainty/01-why-measure/05-msr-traceability.md
source_hash: "e035b58b"
translator: agent
reviewed_by: ""
---

Cân nhà bếp của bạn được chỉnh ở nhà máy bằng vài quả cân thép. Các quả cân đó được kiểm tra với những quả cân tốt hơn ở một phòng thí nghiệm hiệu chuẩn. Những quả cân này lại được kiểm tra với các chuẩn của một viện đo lường quốc gia, và viện đo lường quốc gia thực hiện kilôgam từ $h$ bằng một cân Kibble hoặc một quả cầu silicon (@sec:msr-kilogram). Mỗi bước là một phép so sánh, mỗi phép so sánh có một độ bất định, và mỗi bước chuyển giá trị và độ bất định của nó cho bước kế tiếp bên dưới. VIM gọi kết quả của một chuỗi như thế là có liên kết chuẩn. **Liên kết chuẩn đo lường** là tính chất của một kết quả đo nhờ đó kết quả có thể được liên hệ với một chuẩn tham chiếu, chẳng hạn SI, qua một chuỗi hiệu chuẩn không đứt đoạn và được lập thành văn bản, trong đó mỗi phép hiệu chuẩn góp phần vào độ bất định đo [@jcgm2012vim].

Định nghĩa có ba phần, và mỗi phần đều có thể không được đáp ứng. Chuỗi phải được lập thành văn bản: một giấy chứng nhận ở mỗi bước nói cái gì đã được so sánh với cái gì, và với độ bất định bao nhiêu. Chuỗi phải không đứt đoạn: chỉ một bước không có hồ sơ là cắt kết quả khỏi SI, dù các bước bên trên tốt đến đâu. Và mỗi bước phải thêm độ bất định của nó: một chuỗi chuyển tiếp giá trị nhưng bỏ mất độ bất định thì không có liên kết chuẩn.

## Độ bất định tăng dần xuống dưới chuỗi

@fig:msr-traceability-ladder cho thấy một chuỗi cho một khối lượng 100 g, từ SI đến một cân nhà bếp. Mỗi bậc mang độ bất định chuẩn điển hình mà phép so sánh của chính nó thêm vào. Bậc trên cùng không có độ bất định, vì $h$ là chính xác. Mỗi bậc bên dưới so sánh vật của nó với vật ở bậc trên, nên độ bất định của nó chứa độ bất định của bậc trên và độ bất định của chính phép so sánh của nó. Khi các phép so sánh có sai số độc lập, các độ bất định chuẩn kết hợp theo căn bậc hai của tổng các bình phương, như trong @eq:msr-u-difference; Chương 6 cho thấy vì sao. Tổng này bị chi phối bởi số hạng lớn nhất, nên độ bất định ở một bậc được quyết định bởi phép so sánh kém nhất bên trên nó.

::: figure fig:msr-traceability-ladder {fig=f2-01-traceability-ladder width=1 interactive=traceability-ladder}
Một chuỗi liên kết chuẩn cho một khối lượng 100 g, vẽ thành một cái thang. Mỗi bậc ghi tên một bước và độ bất định chuẩn điển hình, cho 100 g, mà phép so sánh của chính nó thêm vào, trên một thang theo lũy thừa của mười. Các bậc là: SI với $h$ chính xác; một cân Kibble ở một viện đo lường quốc gia, khoảng 1 μg; các chuẩn thép quốc gia, khoảng 5 μg; một quả cân của một phòng thí nghiệm hiệu chuẩn, khoảng 50 μg. Dưới chúng là cân của một xưởng đúc tiền, khoảng 1 mg; hai mươi đồng xu, khoảng 0,5 g; một cân nhà bếp, khoảng 0,6 g. Cho đến các đồng xu, độ bất định tăng nhiều bậc độ lớn.
:::

Các con số trên thang là giá trị điển hình, không phải của một giấy chứng nhận thật, nhưng quy luật của chúng là chung. Độ bất định tăng dần xuống dưới chuỗi, từ 5 đến vài trăm lần từ một bậc sang bậc kế tiếp cho đến các đồng xu, và đỉnh chuỗi tốt hơn rất nhiều so với mức đáy chuỗi cần. Cân nhà bếp không quan tâm cân Kibble tốt đến 1 μg hay đến 10 μg. Nó quan tâm đến các bậc cuối: các đồng xu và chính cái cân.

Các đồng xu của bạn trong bài thực hành của chương này là một bậc của chuỗi. Một xưởng đúc tiền làm đồng xu theo một khối lượng danh nghĩa với một dung sai đã công bố, và kiểm tra chúng trên các cân có liên kết chuẩn với các chuẩn quốc gia. Một dung sai là một cam kết về các đồng xu của một lô, không phải một giấy chứng nhận cho đồng xu của bạn, và những đồng xu đã nằm trong túi nhiều năm bị mất kim loại do mòn. Vì vậy bậc đồng xu yếu hơn một phép hiệu chuẩn: nó chỉ đúng cho đồng xu còn tốt, và độ bất định của nó phải lấy từ dung sai.

::: example ex:msr-coins (Hai mươi đồng xu làm khối lượng tham chiếu)
Một xưởng đúc tiền làm một loại đồng xu có khối lượng danh nghĩa 5,000 g với dung sai $\pm 0{,}20$ g. Bạn đặt 20 đồng xu mới lên một cân nhà bếp. Khối lượng danh nghĩa của chồng xu là bao nhiêu, và độ bất định chuẩn của nó là bao nhiêu?

*Ước lượng.* Khối lượng danh nghĩa là 100 g. Nếu mỗi đồng xu nặng hơn 0,20 g thì chồng xu sẽ nặng hơn 4 g; nhưng các đồng xu khác nhau, có đồng nặng và có đồng nhẹ, nên chồng xu có lẽ lệch ít hơn.

*Một đồng xu.* Chương 2 cho thấy một dung sai $\pm a$, trong đó mọi giá trị đều có khả năng như nhau, cho một độ bất định chuẩn $a/\sqrt{3}$. Với một đồng xu, nó là
$$ 0.20\ \mathrm{g}/\sqrt{3} = \qty{0.115}{g} . $$

*Hai mươi đồng xu độc lập.* Khi độ lệch của các đồng xu so với 5,000 g độc lập với nhau, các độ bất định chuẩn cộng theo bình phương, như trong @eq:msr-u-difference, và chồng xu có
$$ \sqrt{20} \times 0.20\ \mathrm{g}/\sqrt{3} = \qty{0.52}{g} . $$

*Hai mươi đồng xu có chung một độ lệch.* Các đồng xu cùng một lô được dập bằng cùng một khuôn đã mòn, hoặc bị mòn qua cùng những năm lưu hành, có thể có chung một độ lệch. Khi đó các độ lệch tương quan hoàn toàn và cộng theo đường thẳng:
$$ 20 \times 0.20\ \mathrm{g}/\sqrt{3} = \qty{2.3}{g} . $$

*Kiểm tra.* Giá trị thực nằm giữa hai trường hợp, và hiệp phương sai của các đồng xu quyết định nó nằm ở đâu (Chương 7). Cả hai giá trị đều nhỏ hơn 4 g của trường hợp xấu nhất, đúng như phải thế. Bài học cho bài thực hành: hãy lấy đồng xu mới từ các cuộn khác nhau hoặc các năm khác nhau, để trường hợp độc lập là trường hợp hợp lí. Khi đó chồng 20 đồng xu là một chuẩn tham chiếu 100,0 g với độ bất định chuẩn khoảng 0,5 g.
:::

::: check chk:msr-traceability
1. Một nhiệt kế có giấy chứng nhận của một phòng thí nghiệm hiệu chuẩn, nhưng nhiệt kế chuẩn của chính phòng thí nghiệm đó chưa bao giờ được hiệu chuẩn. Một số đọc của nhiệt kế có liên kết chuẩn với SI không? Vì sao?
2. Một chuỗi có ba phép so sánh với các độ bất định chuẩn độc lập 0,01 g, 0,05 g và 0,3 g. Hãy tìm độ bất định chuẩn ở đáy chuỗi. Bạn sẽ cải thiện phép so sánh nào trước?
3. Vì sao những đồng xu bị mòn qua nhiều năm trong túi là một chuẩn tham chiếu kém hơn đồng xu mới, ngay cả khi đã biết khối lượng trung bình của chúng?
:::
