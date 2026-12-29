---
title: Ghi chú
source: content/E3-optics/06-fresnel/notes.md
source_hash: "86279cdb"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Ngày 7 tháng 1 năm 1823, Augustin Fresnel trình bày trước Viện Hàn lâm Khoa học ở Paris công trình của ông. Công trình nói về sự phản xạ của ánh sáng phân cực. Nhiều năm sau công trình mới được in [@fresnel1832]. Ông chưa có lí thuyết điện từ. Ông xem ánh sáng là sóng trong ête đàn hồi. Ông đòi hỏi năng lượng được bảo toàn, và chuyển động dọc theo bề mặt như nhau ở hai phía. Từ đó ông tìm ra định luật sin và định luật tang ở @eq:frs-sine-forms. Định luật tang cho quy tắc Brewster về góc phân cực.
:::

::: note {for=history}
Năm 1815, David Brewster đo góc phân cực của nhiều vật trong suốt, và thấy rằng tang của góc này bằng chiết suất [@brewster1815]. Năm 1849, George Stokes dẫn ra $r' = -r$ và $tt' + r^2 = 1$ từ sự đảo ngược thời gian, chính là lập luận ở @exr:frs-stokes. Về sau, lí thuyết của Maxwell cho điều kiện biên ở @sec:frs-boundary. Từ đó suy ra chính các công thức này mà không cần đến ête.
:::

## Đi tiếp đến đâu

Góc Brewster làm phân cực ánh chói và giúp laser giữ lại một phân cực (@sec:frs-brewster). Pha của phản xạ toàn phần tạo nên khối thoi Fresnel. Sóng phù du trong phản xạ toàn phần chiếu sáng một lớp mỏng trong kính hiển vi (@sec:frs-tir). Chương 7 cộng các trường phản xạ từ hai mặt của màng mỏng. Khi đó cần tính đến sự đổi dấu của $r$ ở vật liệu chiết quang hơn. Điều này giải thích thấu kính có lớp phủ và bong bóng xà phòng. Chương 13 cho chiết suất thay đổi theo bước sóng (@sec:lim-dispersion) và là số phức trong kim loại, nên gương phản xạ phần lớn ánh sáng (@sec:lim-metals). E4 dẫn ra điều kiện biên trong trường hợp tổng quát, khi có điện tích mặt và dòng điện mặt.

## Dữ liệu

Chiết suất của thủy tinh N-BK7, $n = 1{,}5168$ ở \qty{587.6}{nm} và 1,51509 ở \qty{632.8}{nm}, lấy từ catalô của Schott [@schott2014nbk7]. Chiết suất của nước, 1,3334, là giá trị của Daimon và Masumura gần \qty{589}{nm} [@daimon2007]. Cả hai đều lấy từ bộ dữ liệu `refractive-index`, bộ này dùng các công thức liệt kê trên refractiveindex.info [@polyanskiy2024]. Chiết suất của N-BK7 trong ánh sáng lam, 1,52238 ở \qty{486.1}{nm}, và trong ánh sáng đỏ, 1,51432 ở \qty{656.3}{nm}, lấy từ cùng catalô đó. Chiết suất của silica nung chảy, 1,4570 ở \qty{632.8}{nm}, lấy từ Malitson [@malitson1965]. Độ rọi của căn phòng và của đường phố ở @sec:frs-energy và @exr:frs-window là giá trị điển hình, không phải số đo. Các số đo ở @sec:frs-brewster-lab là số đo mô phỏng.

## Các sách khác

Hecht [@hecht2017, Chapter 4] dẫn ra công thức Fresnel bằng cùng các điều kiện biên. Mũi tên quy chiếu của Hecht cho sóng p phản xạ chỉ theo chiều ngược lại. Vì vậy $r_\mathrm{p}$ của Hecht trái dấu với hệ số của ta. Khi tới vuông góc, $r_\mathrm{s}$ và $r_\mathrm{p}$ của Hecht khác dấu nhau. Các mũi tên của ta theo Griffiths [@griffiths2017, Chapter 9], với cách chọn này $r_\mathrm{s} = r_\mathrm{p}$ khi tới vuông góc. Độ phản xạ không phụ thuộc vào cách chọn này. Pedrotti, Pedrotti và Pedrotti [@pedrotti2017, Chapter 23] cho các công thức cùng với nhiều đồ thị.
