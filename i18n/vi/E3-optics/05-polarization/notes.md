---
title: Ghi chú
source: content/E3-optics/05-polarization/notes.md
source_hash: "4e52320f"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Năm 1669, Rasmus Bartholin, giáo sư ở Copenhagen, mô tả ảnh kép của tinh thể canxit từ Iceland. Ông thấy rằng khi xoay tinh thể, một ảnh đứng yên còn ảnh kia đi vòng quanh nó. Huygens giải thích hai ảnh trong cuốn Luận về ánh sáng năm 1690, bằng các sóng con hình cầu và hình elipxoit tròn xoay [@huygens1690]. Ông cũng đặt hai tinh thể nối tiếp nhau. Khi xoay một tinh thể, ông thấy số ảnh và độ sáng của các ảnh thay đổi, như ở @exr:pol-two-crystals. Ông viết rằng ông không tìm ra nguyên nhân.
:::

::: note {for=history}
Năm 1808, Étienne-Louis Malus nhìn qua tinh thể canxit vào các cửa sổ của cung điện Luxembourg ở Paris. Các cửa sổ phản xạ ánh Mặt Trời lúc hoàng hôn. Khi ông xoay tinh thể, một trong hai ảnh của cửa sổ yếu đi rồi lại mạnh lên. Vậy ánh sáng phản xạ từ thủy tinh có một phía riêng, giống như ánh sáng của một ảnh qua canxit. Malus gọi tính chất này là sự phân cực, và công bố định luật của ông năm 1809. Sau đó Fresnel và Young chỉ ra rằng ánh sáng là sóng ngang, nên trường của sóng có một hướng vuông góc với tia.
:::

::: note {for=history}
Hồi còn là sinh viên, Edwin Land làm tấm phân cực đầu tiên từ các tinh thể rất nhỏ xếp thẳng hàng trong màng nhựa. Tấm H năm 1938 là màng polyvinyl alcohol kéo căng nhuộm iốt, và đến nay vẫn là loại thông dụng [@land1951]. Tên của tấm cho biết độ truyền qua: tấm HN38 cho qua \qty{38}{\%} ánh sáng không phân cực.
:::

::: note {for=history}
R. Clark Jones viết phép tính của ông trong một loạt tám bài báo từ năm 1941 đến năm 1956. Bài đầu tiên cho các vectơ và ma trận ở @sec:pol-jones [@jones1941]. Năm 1852, George Stokes đã mô tả ánh sáng phân cực một phần bằng bốn con số. Các tham số Stokes và các ma trận Mueller $4 \times 4$ cũng xử lí được ánh sáng không phân cực. Nhưng chúng mất pha mà vectơ Jones giữ lại.
:::

::: note {for=history}
Martin Schadt và Wolfgang Helfrich mô tả ô nematic xoắn năm 1971 [@schadt1971]. Ô này chỉ cần vài vôn và gần như không cần dòng điện, nên một pin nhỏ có thể nuôi nó. Đồng hồ đeo tay và máy tính bỏ túi có màn hình như vậy ra đời trong những năm 1970. Màn hình máy tính xách tay đến sau.
:::

## Đi tiếp đến đâu

Chương 6 dẫn ra các công thức Fresnel và chỉ ra vì sao ánh chói từ mặt hồ nằm ngang. Ở góc Brewster, phản xạ của một trạng thái phân cực biến mất. Ở phần sau của chương này, các bản tinh thể mỏng biến ánh sáng phân cực thẳng thành phân cực tròn. Ta cũng gặp ánh sáng phân cực của bầu trời và của động vật. E4 dẫn ra $n_\mathrm{o}$ và $n_\mathrm{e}$ từ tenxơ điện môi của tinh thể. Q6 xem sự phân cực của một photon như trạng thái hai mức, viết bằng chính các vectơ ở @tbl:pol-jones-vectors.

## Dữ liệu

Chiết suất của canxit và thạch anh lấy từ các công thức Sellmeier của Ghosh [@ghosh1999], $n^2 - 1 = C_1 + C_2\lambda^2/(\lambda^2 - C_3) + C_4\lambda^2/(\lambda^2 - C_5)$, với các hệ số theo refractiveindex.info. Độ truyền qua của tấm HN38 là giá trị mà tên của tấm cho biết. Giá trị $T_2 = 0{,}001$ với ánh sáng lục là giả định, không phải số đo. Độ phân cực của bầu trời quang lấy từ các ảnh chụp toàn bầu trời của Pust và Shaw [@pust2008].

## Các sách khác

Hecht [@hecht2017, Chapter 8] trình bày sự phân cực, kính phân cực, lưỡng chiết và các bản lệch pha, và viết sóng dưới dạng $e^{i(kz - \omega t)}$. Vì vậy các vectơ Jones của Hecht là liên hợp phức của các vectơ ở chương này, với cùng tên gọi cho chiều quay. Pedrotti, Pedrotti và Pedrotti [@pedrotti2017, Chapters 14 and 15] trình bày phép tính Jones và cách tạo ra ánh sáng phân cực.
