---
title: Các hạt đồng nhất
source: content/Q2-quantum-mechanics/10-identical-particles/index.md
source_hash: "4a8f7085"
translator: agent
reviewed_by: ""
---

::: figure fig:idp-opening {fig=q2-10-opening width=1}
Năng lượng cần để tách electron ngoài cùng ra khỏi nguyên tử, với 54 nguyên tố đầu tiên [@kramida2026]. Mỗi nguyên tố được ghi bằng số hiệu nguyên tử $Z$, tức là số electron của nó. Neon ($Z = 10$) và natri ($Z = 11$) đứng cạnh nhau.
:::

Neon là một trong những chất lười nhất trên Trái Đất. Nó phát sáng hàng chục năm trong ống thuỷ tinh mà không hề phản ứng với thuỷ tinh hay với kim loại nóng bên trong. Natri nhiều hơn nó một electron. Thả một mẩu natri vào nước, và nó xèo lên, chảy ra và thường bốc cháy.

@fig:idp-opening cho thấy sự khác nhau ấy bằng con số. Bạn cần $\qty{21.6}{eV}$ để kéo một electron ra khỏi nguyên tử neon. Với natri, $\qty{5.1}{eV}$ là đủ, vậy electron cuối cùng của nó bị giữ rất lỏng. Sau đó đường cong leo lên chậm, rơi xuống ở kali, leo lên rồi lại rơi xuống. Bốn lần nó rơi từ một đỉnh cao xuống một thung lũng sâu.

Hãy so điều này với điều mà Chương 8 khiến bạn chờ đợi. Mức thấp nhất của nguyên tử là 1s, và electron có xu hướng đi xuống. Cứ cho tất cả chúng ngồi ở 1s. Hạt nhân natri mạnh hơn hạt nhân neon, nên natri phải giữ electron của mình chặt hơn. Đường cong sẽ leo lên từ nguyên tố này sang nguyên tố kia, không có lấy một thung lũng. Mọi nguyên tử sẽ nhỏ, khó phá vỡ và khó liên kết với nhau. Sẽ không có muối, không có nước và không có sự sống.

Vậy có điều gì đó không cho electron cuối cùng của natri vào các mức thấp. Đó không phải là lực đẩy giữa các electron. Lực ấy quá yếu để làm việc này, và bạn sẽ tự tính ra. Lí do thì lạ hơn: hai electron giống nhau hoàn toàn đến mức câu hỏi "hạt nào?" không có câu trả lời. Chương này bắt đầu từ ý nghĩ đó và kết thúc ở bảng tuần hoàn.

Mục 1 hỏi: hai hạt không có nhãn nghĩa là gì? Khi hoán đổi hai hạt như thế, trạng thái của chúng chỉ có thể đổi dấu, không thể đổi gì khác (@sec:idp-no-labels). Mục 2 cho thấy cả hai dấu đều có trong tự nhiên, và chúng chia mọi hạt thành hai họ (@sec:idp-two-signs). Ở Mục 3, dấu trừ không cho hai electron ở cùng một trạng thái, và một cái hộp được lấp đầy từ dưới lên (@sec:idp-pauli). Mục 4 xét các cặp hạt. Có những hạt ở gần nhau thường xuyên hơn mức ngẫu nhiên, có những hạt lại ít hơn, mà không lực nào gây ra điều đó. Các nguyên tử heli đang rơi cho thấy cả hai trường hợp (@sec:idp-bunching).

Phần còn lại của chương chuyển sang nguyên tử thật. Nguyên tử heli có hai electron, và các mức của nó gồm hai loại dường như không biết gì về nhau (@sec:idp-helium). Khi có nhiều electron hơn, mỗi electron chuyển động trong trường trung bình của tất cả các electron khác, và trường này làm thay đổi thứ tự các mức (@sec:idp-screening). Khi ấy bạn đọc được bảng các nguyên tố theo từng hàng, với các hàng dài 2, 8, 8 và 18 (@sec:idp-periodic-table). Một mẩu kim loại là một cái hộp chứa một biển electron, và một ngôi sao đã cháy hết đứng vững được nhờ một biển như thế (@sec:idp-sea). Trong bài thực hành, bạn tự tìm ra các lớp electron trong một bảng số đo (@lab:idp-ionization).

## Mục tiêu

Học xong chương này, bạn có thể:

- nói được vì sao hai electron không có nhãn, và điều đó đòi hỏi gì ở trạng thái của chúng;
- viết ra trạng thái của hai boson và của hai fermion, và kiểm tra dấu của chúng;
- xác định một nguyên tử là boson hay fermion;
- suy ra nguyên lí Pauli từ cái dấu, và nói được "cùng một trạng thái" nghĩa là gì;
- xếp electron vào một cái hộp và tìm năng lượng của nó;
- giải thích vì sao người ta gặp các boson ở gần nhau thường xuyên hơn, còn các fermion thì ít hơn, mà không cần lực nào;
- giải thích vì sao hai loại heli có các mức khác nhau;
- đọc bảng tuần hoàn từ thứ tự các mức, và kiểm tra nó bằng các năng lượng ion hoá.

## Kiến thức cần có

Bạn cần cái hộp và các mức của nó (@eq:sst-box), hình lập phương (@eq:agm-box), và cách đếm các trạng thái của hiđrô (@sec:hyd-counting). Từ Chương 5, bạn cần quy tắc Born (@eq:brk-born) và sáu quy tắc (@law:brk-rules). Chương 6 đã cho bạn biết một đại lượng được bảo toàn nghĩa là gì (@sec:cmt-conserved). Với heli, bạn cần các trạng thái của hai spin (@eq:spn-triplet, @eq:spn-singlet) và một electron có vị trí và spin (@sec:spn-space-and-spin). Định thức xuất hiện ở Mục 3. Nếu bạn chưa gặp định thức, hãy đọc về nó trước (math3:A1). Hoán vị và dấu của hoán vị có trong math3:A2, còn tích phân trên một hình vuông có trong math3:N2.

## Dự đoán

Trước khi đọc tiếp, hãy ghi lại các câu trả lời của bạn. Bạn sẽ kiểm tra chúng trong chương này.

1. Hai electron gặp nhau rồi bay ra xa. Nếu quan sát đủ kĩ, bạn có biết được electron nào đã đến từ bên trái không?
2. @fig:idp-opening sẽ trông thế nào nếu mọi electron của nguyên tử đều được ngồi ở 1s? Hãy vẽ đường cong tới natri.
3. Bạn hoán đổi hai electron trong một nguyên tử. Trạng thái thay đổi thế nào?
4. Nguyên tử heli có hai electron, hai proton và thường có hai neutron. Một loại hiếm chỉ có một neutron. Điều này có làm cho chất khí hay chất lỏng gồm các nguyên tử ấy khác đi không?
5. Hai hạt khác loại ở chung một cái hộp, một hạt ở trạng thái thấp nhất và một hạt ở trạng thái kế tiếp. Trong 100 lần thì 50 lần cả hai ở cùng một nửa hộp. Với hai electron có cùng spin, con số này có thể khác đi không?
6. Bạn đặt năm electron vào một cái hộp nhỏ. Năng lượng thấp nhất có gấp năm lần năng lượng thấp nhất của một electron không?
7. Các electron tránh nhau. Nếu không có điện tích, hai electron có cùng spin có còn tránh nhau không?
8. Một electron ở trong ngón tay bạn và một electron khác ở trên Mặt Trăng. Electron thứ nhất có biết rằng electron thứ hai tồn tại không?
