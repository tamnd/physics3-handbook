---
title: Ghi chú
source: content/E3-optics/02-reflection-refraction/notes.md
source_hash: "39af1337"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Định luật sin có ba người phát hiện. Ibn Sahl, ở triều đình Baghdad vào khoảng năm 984, viết một luận văn về gương đốt và thấu kính. Trong đó ông vẽ tia khúc xạ bằng một cách dựng tương đương với định luật sin. Ông dùng nó để tạo hình một thấu kính hội tụ ánh sáng song song về một điểm [@rashed1990]. Công trình của ông thất lạc với châu Âu. Thomas Harriot tìm ra định luật ở Anh năm 1602, và Willebrord Snell ở Leiden năm 1621, nhưng cả hai đều không công bố. Descartes công bố nó năm 1637 trong cuốn Dioptrique. Mô hình ánh sáng của ông là một quả bóng đi nhanh hơn trong nước, ngược với sự thật.
:::

::: note {for=history}
Fermat không chấp nhận lập luận của Descartes. Năm 1662, ông suy ra định luật sin theo một cách khác. Ông giả định rằng ánh sáng đi theo đường có thời gian ngắn nhất và đi chậm hơn trong vật liệu đặc hơn. Những người theo Descartes phản bác rằng ánh sáng không thể biết trước đường nào nhanh nhất. Huygens đưa ra lập luận sóng của @sec:rfr-snell năm 1690 [@huygens1690], và Foucault đo được tốc độ chậm hơn trong nước năm 1850. Câu hỏi vì sao nguyên lí này đúng phải chờ tới các sóng của Fresnel. Ở dạng lượng tử, nó còn phải chờ tới các đường đi của Feynman [@feynman1963].
:::

::: note {for=history}
Daniel Colladon cho thấy ánh sáng bị giam trong tia nước ở Geneva năm 1841. Ông muốn khán giả thấy hình dạng các tia nước ông nghiên cứu. Vì vậy ông chiếu ánh sáng dọc theo chúng trong phòng tối. Ông mô tả hiện tượng này năm 1842 [@colladon1842]. Hơn một thế kỉ sau, Kao và Hockham chỉ ra rằng sợi thủy tinh đủ tinh khiết truyền được ánh sáng qua nhiều kilômét [@kao1966]. Kao nhận chung giải Nobel Vật lí năm 2009 nhờ công trình này.
:::

## Đi tiếp đến đâu

Chương 3 áp dụng định luật Snell cho các mặt cong và tìm ảnh của thấu kính và gương cong. Chương 6 tìm xem bề mặt phản xạ bao nhiêu ánh sáng, từ các trường của E1. Chương này cũng cho thấy sóng phản xạ toàn phần lan qua bề mặt một đoạn ngắn. Vì vậy mặt thứ hai đặt sát phía sau sẽ cho ánh sáng đi qua. Chương 13 tìm tốc độ của xung trong thủy tinh, và từ đó tìm độ giãn còn lại trong sợi quang đơn mode (@sec:lim-group). Chương đó cũng giải thích vì sao chiết suất, và do đó góc lệch của lăng kính, phụ thuộc vào màu. Ngoài tập này, F4 xem nguyên lí thời gian ngắn nhất như một đường dừng trong phép tính biến phân. Tổng theo các đường đi của Feynman trở lại trong Q3 dưới dạng tích phân đường. E4 xem sợi quang như ống dẫn sóng, còn B5 dùng sợi quang để nhìn vào bên trong cơ thể.

## Dữ liệu

Các góc của Ptolemy từ không khí vào nước lấy từ Quyển 5 cuốn Quang học của ông, theo bản dịch của Smith [@smith1996]. Chiết suất của nước, 1,333, và của thủy tinh crown, 1,52, là các giá trị của Chương 1 cho ánh sáng vàng [@haynes2016]. Chiết suất của không khí ở \qty{20}{°C} và áp suất thường là $1 + 2{,}73 \times 10^{-4}$. Giá trị này suy ra từ giá trị của Chương 1 ở \qty{0}{°C}, với $n - 1$ tỉ lệ với khối lượng riêng. Bộ dữ liệu `refractive-index` lấy các giá trị từ cơ sở dữ liệu refractiveindex.info [@polyanskiy2024]. Bộ này chứa chiết suất của nước ở \qty{20}{°C} [@daimon2007], của thủy tinh N-BK7 [@schott2014nbk7] và của silica nung chảy [@malitson1965] theo bước sóng. Bài thực hành dùng giá trị của bộ này cho nước ở \qty{650}{nm}, 1,3317 so với chân không. Chiết suất của kim cương, 2,42 cho ánh sáng vàng, lấy từ sổ tay [@haynes2016]. Suy hao của sợi quang lấy từ Kao và Hockham [@kao1966], từ Kapron, Keck và Maurer [@kapron1970] và từ Tamura cùng cộng sự [@tamura2018]. Hệ số của sợi quang chiết suất biến đổi lấy từ Gloge và Marcatili [@gloge1973].

## Các sách khác

Hecht [@hecht2017, Chapter 4] suy ra các định luật phản xạ và khúc xạ theo ba cách. Đó là từ mặt sóng của Huygens, từ nguyên lí thời gian ngắn nhất và từ các trường. Sách này cũng trình bày lăng kính. Pedrotti, Pedrotti và Pedrotti [@pedrotti2017, Chapter 2] đưa ra cùng các định luật với nhiều bài toán giải sẵn về bản mặt song song và lăng kính. Feynman [@feynman1963, Chapter 26] xây dựng cả hai định luật từ nguyên lí thời gian ngắn nhất, với người cứu hộ và ảo ảnh, chỉ trong vài trang. Hecht [@hecht2017, Chapter 5] trình bày phản xạ toàn phần trong lăng kính và sợi quang, cùng với khẩu độ số và độ giãn của xung.
