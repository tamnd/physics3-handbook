---
title: Phương pháp biến phân và phép gần đúng WKB
source: content/Q2-quantum-mechanics/12-variational-and-wkb/index.md
source_hash: "977347fd"
translator: agent
reviewed_by: ""
---

::: figure fig:vwk-opening {fig=q2-12-opening width=1}
Năng lượng của heli tính từ sáu lời đoán cho hàm sóng của nó. Mỗi lời đoán có nhiều số tự do hơn lời đoán trước. Đường đỏ là giá trị đo được. Các năng lượng hạ dần xuống đường ấy, và không cái nào vượt qua nó.
:::

Nguyên tử heli có một hạt nhân và hai electron. Như vậy là nhiều hơn hiđrô một hạt, và thế đã là quá nhiều. Chưa ai viết ra được hàm sóng chính xác của heli, và có lí do vững vàng để nghĩ rằng một công thức gọn gàng cho nó không tồn tại.

Vậy hãy đoán. Lấy một hàm sóng đơn giản trông có vẻ gần đúng, và để ngỏ một con số trong đó. Tính năng lượng trung bình, rồi chọn con số làm cho nó thấp nhất. Việc này tốn một trang biến đổi đại số. Kết quả là $-\qty{77.5}{eV}$, còn giá trị đo được là $-\qty{79.0}{eV}$ [@kramida2026]. Một lời đoán với một số tự do chỉ sai 2 phần trăm. Những lời đoán tốt hơn thì càng lúc càng đến gần, @fig:vwk-opening.

Trong hình có hai điều lạ. Hàm sóng chỉ là một lời đoán, mà lại là một lời đoán kém. Vì sao năng lượng của nó tốt đến thế? Và mọi điểm đều nằm trên đường đỏ. Một lời đoán có thể sai theo cả nghìn cách. Vì sao năng lượng của nó không bao giờ quá thấp? Câu trả lời cho cả hai câu hỏi là một lập luận ngắn, và lập luận ấy biến việc đoán thành một phương pháp. Bạn được lấy bất cứ hàm sóng nào mình thích, và năng lượng thấp nhất sẽ thắng.

Đó là nửa đầu của chương. Mục 1 đưa ra lập luận (@sec:vwk-bound), và Mục 2 thử nó với cái hộp và với hiđrô, nơi bạn đã biết sự thật (@sec:vwk-first-guesses). Rồi đến heli (@sec:vwk-helium). Mục 4 hỏi vì sao một electron giữ được hai proton lại với nhau. Đó là liên kết hoá học đơn giản nhất (@sec:vwk-bond).

Nửa sau đi một con đường khác. Nhiều bài toán có thế năng thay đổi chậm so với bước sóng. Khi ấy ta viết được ngay hàm sóng, với một bước sóng thay đổi từ chỗ này sang chỗ khác (@sec:vwk-wkb). Bạn tìm các mức bằng cách đếm sóng giữa hai bức tường (@sec:vwk-levels). Cách này dùng được cho những neutron nảy trên một tấm gương, chỉ cao vài phần trăm milimét (@sec:vwk-neutrons). Nó cũng làm nốt một việc còn dở từ Chương 3, đó là thừa số đứng trước tốc độ xuyên hầm (@sec:vwk-tunnel). Trong bài thực hành, bạn tìm lần nảy thấp nhất trong số liệu thật (@lab:vwk-neutrons).

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh rằng năng lượng trung bình của một lời đoán bất kì không bao giờ nằm dưới trạng thái cơ bản;
- chọn một lời đoán có một số tự do, và tìm giá trị tốt nhất của số ấy;
- tính năng lượng của heli, và nói được con số tốt nhất có nghĩa gì;
- giải thích vì sao một electron có thể gắn hai proton lại với nhau;
- viết ra hàm sóng WKB, và nói được nó đúng ở đâu, hỏng ở đâu;
- tìm các mức năng lượng và tốc độ xuyên hầm từ một tích phân;
- dự đoán các neutron chậm nảy cao bao nhiêu trên một tấm gương.

## Kiến thức cần có

Bạn cần tổng theo các trạng thái và năng lượng trung bình (@eq:sst-overlap, @eq:sst-energy-mean), cùng bước sóng thay đổi theo vị trí (@eq:sst-local-wavelength). Từ Chương 3, bạn cần ước lượng cho sự xuyên hầm (@eq:tnl-gamow), và từ Chương 4 là các mức của dao động tử (@eq:qho-levels). Chương 8 đã cho bạn trạng thái cơ bản của hiđrô (@eq:hyd-ground) và sự cân bằng giữa các năng lượng của nó (@eq:hyd-balance). Chương 10 cho biết những spin nào đi với phần không gian đối xứng (@eq:idp-full). Từ Chương 11, bạn cần năng lượng đẩy trung bình của hai electron (@eq:ptb-helium) và bảng số cho hai trạng thái có cùng một năng lượng (@eq:ptb-table). Cách tìm cực tiểu của một hàm số có trong math3:N1.

## Dự đoán

Trước khi đọc tiếp, hãy viết ra các câu trả lời của bạn. Bạn sẽ kiểm tra chúng trong chương.

1. Bạn đoán hàm sóng của một trạng thái cơ bản rồi tính năng lượng trung bình của nó. Kết quả sẽ quá cao, quá thấp, hay cả hai đều có thể xảy ra?
2. Lời đoán của bạn sai khoảng 10 phần trăm. Sai số của năng lượng lớn hơn 10 phần trăm, xấp xỉ như thế, hay nhỏ hơn?
3. Hai electron cùng ở trong một nguyên tử heli. Mỗi electron che bớt hạt nhân một chút trước mắt electron kia. Mỗi electron cảm thấy một điện tích khoảng bao nhiêu: 1, 1,3, 1,7 hay 2?
4. Một electron bay quanh hai proton. Nó phải ở đâu để giữ chúng lại với nhau?
5. Một hạt chuyển động trong một thung lũng. Bước sóng của nó ngắn ở đâu, dưới đáy hay gần các điểm quay lui? Sóng cao ở đâu?
6. Bạn thả một neutron xuống một tấm gương hoàn hảo, từ những độ cao ngày càng nhỏ. Có một lần nảy thấp nhất hay không? Nếu có, nó lớn cỡ một nguyên tử, một tế bào hay một hạt cát?
7. Hai rào thế có cùng độ rộng và độ cao đối với sự xuyên hầm. Một rào có mép sắc, rào kia có sườn thoai thoải. Hạt đi qua rào nào nhiều hơn?
