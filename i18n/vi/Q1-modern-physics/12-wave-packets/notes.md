---
title: Ghi chú
source: content/Q1-modern-physics/12-wave-packets/notes.md
source_hash: "27a61973"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Werner Heisenberg viết bài báo về hệ thức bất định ở Copenhagen trong những tháng đầu năm 1927. Khi đó Niels Bohr đang đi trượt tuyết [@heisenberg1927]. Trở về, Bohr phát hiện một chỗ sai trong cách giải thích kính hiển vi. Giới hạn đến từ độ mở của thấu kính, chứ không chỉ từ cú hích của photon. Heisenberg thêm vào bản in thử một ghi chú cảm ơn Bohr. Ông nhận giải Nobel Vật lí năm 1932 cho việc sáng lập cơ học lượng tử.
:::

Các từ tiếng Đức của Heisenberg mang nghĩa không chính xác và không xác định. Từ uncertainty trong tiếng Anh, tức bất định, ra đời sau, và nó gợi ý sự thiếu hiểu biết nhiều hơn các từ gốc. Các độ rộng của Heisenberg còn lỏng lẻo, và hệ thức của ông có dạng $\Delta x\,\Delta p \sim h$.

Earle Hesse Kennard, một nhà vật lí Mĩ ở Đại học Cornell, đưa ra dạng chính xác ngay trong năm ấy [@kennard1927]. Ông định nghĩa các độ rộng là độ lệch chuẩn, chứng minh $\Delta x\,\Delta p_x \geq \hbar/2$, và chỉ ra rằng hàm Gauss đạt tới giới hạn đó. Trong cùng bài báo, ông tính sự nhoè của một bó sóng Gauss tự do, tức là kết quả của @thm:wpk-spreading. Năm 1929, Howard Percy Robertson mở rộng chứng minh cho hai đại lượng bất kì mà thứ tự đo chúng có ảnh hưởng tới kết quả [@robertson1929].

Phần toán học có trước phần vật lí. Một hàm và biến đổi Fourier của nó không thể cùng hẹp. Các kĩ sư vô tuyến đã biết sự đánh đổi giữa độ dài của một tín hiệu và dải tần của nó. Năm 1946, Dennis Gabor viết điều này thành một hệ thức bất định cho tín hiệu, và ông lấy hệ thức lượng tử làm khuôn mẫu [@gabor1946]. Về sau Gabor nhận giải Nobel Vật lí năm 1971 cho phát minh ra phép chụp ảnh toàn kí.

Từ cuối những năm 1940, Clifford Shull đã dùng neutron để tìm vị trí của các nguyên tử trong tinh thể, lúc đầu ở Oak Ridge cùng Ernest Wollan [@shull1995]. Ở Viện Công nghệ Massachusetts, ông chuyển sang nghiên cứu chính hạt neutron, và phép thử khe đơn năm 1969 là một trong những nghiên cứu ấy [@shull1969]. Ông cùng Bertram Brockhouse nhận giải Nobel Vật lí năm 1994 cho các công trình về tán xạ neutron.

## Ứng dụng ngày nay

Ngày nay laser tạo ra những xung sáng dài vài femtô giây. Theo hệ thức giữa thời gian và tần số, một xung như vậy phải chứa một dải màu rộng. Một xung 5 fs ở bước sóng 800 nm có dải tần rộng khoảng 90 THz, trải từ khoảng 720 đến 910 nm ở nửa độ cao (@eq:ftr-fwhm-product). Các xung atô giây, dùng để theo dõi electron trong nguyên tử, đã được trao giải Nobel Vật lí năm 2023. Người tạo ra chúng phải giữ mọi màu cùng pha, vì thuỷ tinh và không khí làm cong $\omega(k)$ và làm xung nhoè ra, như @sec:wpk-spreading mô tả.

Những đám mây nguyên tử được làm lạnh tới vài phần triệu kelvin được thả ra khỏi bẫy và chụp ảnh khi chúng bay tản ra. Kích thước đám mây sau một khoảng thời gian đã biết cho ta độ trải động lượng của nó, như trong @eq:wpk-late. Phương pháp đo thời gian bay này là cách thông dụng để quan sát một ngưng tụ Bose-Einstein.

Các máy dò sóng hấp dẫn đo chuyển động của những tấm gương $\qty{40}{kg}$ tới cỡ $10^{-19}$ m. Ở mức đó, hệ thức bất định của chính ánh sáng dùng để đo gương giới hạn độ nhiễu. Từ năm 2019, các máy dò dùng ánh sáng nén, loại ánh sáng chuyển một phần độ trải từ một đại lượng của ánh sáng sang một đại lượng khác ít gây hại hơn.

## Sách khác

Krane trình bày bó sóng và hệ thức bất định ở mức của tập này [@krane2019]. Eisberg và Resnick viết kĩ hơn về kính hiển vi và về ý nghĩa của các độ rộng [@eisberg1985]. Chương thứ hai của Feynman, Leighton và Sands dùng khe hẹp và kích thước nguyên tử để cho thấy hệ thức có nghĩa gì. Sách được đọc miễn phí trên mạng [@feynman1965]. Griffiths và Schroeter tính đầy đủ bó sóng Gauss tự do và chứng minh hệ thức tổng quát của Robertson [@griffiths2018].

## Thảo luận

- Một âm kéo dài mãi mãi có một tần số duy nhất. Một âm kéo dài một giây thì không. Độ trải tần số của một tiếng bíp ngắn là tính chất của tiếng bíp, hay của tai và dụng cụ của chúng ta?
- Hệ thức thường được giải thích bằng cú hích của một photon trong kính hiển vi. Hình ảnh đó đúng ở chỗ nào, và bỏ sót điều gì?
- Một máy dò xác định mỗi vị trí của electron tới $\qty{0.001}{nm}$. Vì sao độ trải của các kết quả vẫn có thể là $\qty{0.1}{nm}$?
- Hai vận tốc pha, $v/2$ và $c^2/v$, cùng mô tả một electron. Vì sao không ai lo lắng rằng chúng không khớp nhau?
- Một bó sóng electron cỡ nguyên tử rộng gấp đôi trong một phần ba femtô giây. Vì sao các electron trong nguyên tử không nhoè ra mất?
- Trong chân không, một hạt bụi sẽ nhoè ra sau khoảng một năm. Thế giới cổ điển với những vị trí xác định là hệ quả của kích thước, của va chạm, hay của cả hai?
- Dạng của Kennard dùng độ lệch chuẩn có hằng số $\hbar/2$, còn khe hẹp cho $h$. Đó có phải là hai định luật khác nhau không?
- Độ rộng tự nhiên của một vạch phổ thường được giải thích rằng một mức sống ngắn có thể vay mượn năng lượng trong chốc lát. Cách giải thích ấy sai ở chỗ nào?

## Đi tiếp đến đâu

Một hạt đang ở đâu đó là một bó sóng. Các độ rộng của nó theo vị trí và theo số sóng đánh đổi lẫn nhau, và với sóng vật chất sự đánh đổi ấy là $\Delta x\,\Delta p_x \geq \hbar/2$. Các độ rộng là độ trải của một trạng thái, mà kính hiển vi hay khe hẹp mỗi thứ cho thấy theo cách riêng. Một bó sóng tự do chuyển động với tốc độ của hạt và nhoè ra, nhanh với electron và chậm với hạt bụi. Mục 5 dùng hệ thức để ước lượng kích thước và năng lượng của nguyên tử hiđrô. Mục 6 so sánh nó với các neutron của Shull, và bài thực hành ở Mục 7 đo sự đánh đổi bằng âm thanh và ánh sáng. Chương 13 viết ra phương trình làm các bó sóng chuyển động, phương trình Schrödinger.
