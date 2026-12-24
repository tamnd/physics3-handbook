---
title: Ghi chú
source: content/B1-physics-of-everyday-things/10-colour-and-light/notes.md
source_hash: "8253d227"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
**Newton và lăng kính.** Năm 1666, Isaac Newton cho một chùm sáng Mặt Trời mảnh đi qua một lỗ trên cánh cửa chớp và tới một lăng kính thủy tinh. Trên bức tường phía xa, vệt sáng tròn trở thành một dải màu dài, đỏ ở một đầu và tím ở đầu kia [@newton1704]. Rồi ông cho một màu của dải đi qua một lăng kính thứ hai. Nó lại bị lệch nhưng vẫn giữ một màu. Vậy lăng kính không tạo ra các màu: nó chỉ tách các màu vốn đã có trong ánh sáng trắng, như @sec:col-refraction mô tả.

**Young và ba loại cảm biến.** Năm 1802, Thomas Young lập luận rằng võng mạc không thể chứa một cảm biến riêng cho mỗi màu. Ông đề xuất chỉ có ba loại, mỗi loại nhạy với một màu chính, và mọi màu ta thấy là một hỗn hợp của ba tín hiệu của chúng [@young1802]. Ba loại tế bào nón của @sec:col-light-and-colour được đo hơn 150 năm sau đó. Các đường cong của chúng trên @fig:col-cones là các đường cong của CIE năm 2006 [@cie2006].

**Rayleigh và bầu trời xanh.** Năm 1871, John William Strutt, về sau là Lord Rayleigh, tính ra cách một hạt nhỏ hơn bước sóng rất nhiều tán xạ ánh sáng [@rayleigh1871]. Công suất tán xạ ra tỉ lệ với một chia lũy thừa bậc bốn của bước sóng, và ánh sáng tán xạ vuông góc ra phân cực. Lúc đầu ông nghĩ tới bụi mịn trong không khí. Các nghiên cứu sau đó cho thấy chính các phân tử của không khí tán xạ ánh sáng, như trong @sec:col-scattering.
:::

## Nguồn và tài liệu đọc thêm

- **Một giáo trình nhập môn.** Chương 25 của OpenStax College Physics trình bày định luật khúc xạ và phản xạ toàn phần. Sách cũng trình bày sự tán sắc ánh sáng trắng qua lăng kính và cầu vồng [@urone2022]. Chương 26 của sách trình bày mắt và thị giác màu. Cả hai đều miễn phí.
- **Quang học.** Cuốn *Optics* của Hecht là giáo trình nhập môn chuẩn về môn này [@hecht2017]. Sách trình bày sự tán xạ, sự tán sắc và sự phân cực với nhiều toán học hơn chương này.
- **Màu của ánh sáng Mặt Trời.** Bộ dữ liệu `solar-g173` chứa các phổ chuẩn của ánh sáng Mặt Trời phía trên khí quyển và ở mặt đất [@astm2003]. Hãy vẽ hai phổ và tìm các khe hở do ôxi và hơi nước cắt ra.
- **Các tế bào nón.** CIE cho các đường cong tế bào nón của @fig:col-cones dưới dạng một bảng miễn phí [@cie2006]. Bộ dữ liệu `cone-fundamentals` chính là bảng đó, và bạn có thể thử các cặp đồng màu của riêng mình với nó.
- **Không khí.** Bodhaine và các cộng sự cho độ sâu quang học của không khí sạch ở mỗi bước sóng [@bodhaine1999]. Kasten và Young cho khối khí quyển của một khí quyển thật ở mỗi độ cao của Mặt Trời [@kasten1989].
- **Chiết suất của nước.** Daimon và Masumura đo chiết suất của nước từ vùng tử ngoại tới vùng hồng ngoại [@daimon2007]. Cơ sở dữ liệu refractiveindex.info tập hợp các số liệu như vậy cho nước, thủy tinh và nhiều vật liệu khác [@polyanskiy2024].

## Giới hạn của mô hình

- **Lũy thừa bậc bốn.** @eq:col-rayleigh đúng với các vật tán xạ nhỏ hơn bước sóng rất nhiều. Mù, khói và bụi mịn có các hạt cỡ bước sóng, và chúng tán xạ mọi màu đều hơn. Vì thế bầu trời có mù trông nhạt và hơi trắng.
- **Không khí sạch và khô.** Độ sâu quang học 0,1 ở $\qty{550}{nm}$ chỉ tính các phân tử. Không khí thật có thêm mù, và gần đường chân trời mù có thể làm sự suy giảm tăng gấp đôi hoặc gấp ba.
- **Lớp vỏ không khí.** @eq:col-air-mass coi không khí là một lớp vỏ có một khối lượng riêng, dày $\qty{8}{km}$. Không khí thật loãng dần theo độ cao và bẻ cong ánh sáng từ Mặt Trời ở thấp. Vậy khối khí quyển ở đường chân trời khoảng 38, chứ không phải 39,9.
- **Một lần tán xạ.** Chương này chỉ tính ánh sáng tán xạ một lần. Trên đường tới mắt, một phần ánh sáng bị tán xạ hai lần hoặc hơn. Điều đó thêm một chút màu trắng vào màu lam của bầu trời, nhiều nhất ở gần đường chân trời.
- **Ôzôn.** Lúc hoàng hôn, ánh sáng đi qua một quãng dài qua lớp ôzôn trên cao, lớp này lấy đi một phần màu cam và màu vàng. Nó giúp bầu trời trên đầu giữ màu lam sau khi Mặt Trời lặn, điều mà riêng sự tán xạ không giải thích được đầy đủ.
- **Ba con số.** Cặp đồng màu của @fig:col-metamer khớp với ba loại tế bào nón của một con mắt trung bình. Khoảng một trong mười hai người đàn ông có các tế bào nón khác đi, và với người đó hai ánh sáng có thể không khớp.
- **Một mặt nhẵn.** @eq:rfr-snell và @eq:col-critical đúng với một mặt phẳng, nhẵn. Các gợn sóng trên mặt bể bơi làm ảnh vỡ thành những mảnh chuyển động.
- **Một nhiệt độ.** Chiết suất của nước giảm một chút khi nước ấm lên, khoảng 0,0001 cho mỗi $\qty{1}{°C}$ quanh nhiệt độ phòng. Chương này lấy nước ở $\qty{20}{°C}$.

## Ứng dụng ngày nay

- **Màn hình và máy ảnh.** Màn hình điện thoại tạo ra mọi màu từ ba loại ánh sáng, đỏ, lục và lam. Cách này dùng được vì mắt chỉ có ba loại tế bào nón, như các cặp đồng màu cho thấy.
- **Pha màu sơn.** Một cửa hàng pha sơn đo phổ của một mẫu và tìm một hỗn hợp cho cùng ba đáp ứng của tế bào nón. Hai loại sơn như vậy vẫn có thể trông khác nhau dưới một đèn khác, vì phổ của chúng khác nhau.
- **Kính râm.** Kính râm phân cực chặn ánh sáng dao động ngang. Chúng làm tối ánh sáng chói phản xạ từ mặt nước và mặt đường, và bầu trời xanh ở $\qty{90}{°}$ cách Mặt Trời.
- **Sợi quang.** Một sợi thủy tinh dẫn ánh sáng đi nhiều kilômét nhờ phản xạ toàn phần. Phần lớn dữ liệu của internet đi theo cách này.
- **Điện mặt trời.** Các kĩ sư đánh giá tấm pin mặt trời bằng phổ chuẩn ở mặt đất, đường cong toàn phần của `solar-g173`. Tổng của nó gần $\qty{1000}{W/m^2}$.
- **Đo chiết suất.** Một khúc xạ kế đo góc giới hạn ở một lớp chất lỏng mỏng. Từ góc đó, dụng cụ tìm ra lượng đường trong nước quả hay lượng muối trong nước biển.

## Thảo luận

- Một người bạn nói bầu trời có màu lam vì nó phản chiếu biển. Bạn sẽ hỏi gì để kiểm tra ý kiến đó?
- Vì sao bầu trời trên Mặt Trăng đen ngay cả lúc giữa trưa?
- Vì sao khói từ điếu thuốc lá trông màu lam trên nền tường tối, còn khói mà người hút thở ra lại trông màu trắng?
- Một người bơi dưới nước nhìn lên và thấy cả bầu trời trong một ô cửa tròn. Người bơi có thể thấy gì bên ngoài ô cửa?
- Hai chiếc áo trông cùng màu trong cửa hàng và khác màu dưới ánh sáng ban ngày. Làm sao có chuyện đó?
- Vì sao một viên kim cương lấp lánh hơn một mẩu thủy tinh cùng hình dạng?

## Đi tiếp đến đâu

Ánh sáng Mặt Trời chứa mọi bước sóng của dải nhìn thấy, và mắt phân loại chúng chỉ với ba loại tế bào nón. Hai ánh sáng cho cùng ba đáp ứng thì trông giống nhau, dù phổ của chúng khác nhau. Các phân tử nhỏ tán xạ sóng ngắn nhiều nhất, theo một chia lũy thừa bậc bốn của bước sóng. Vì thế bầu trời có màu lam, và Mặt Trời ngả cam rồi đỏ khi ánh sáng của nó đi qua một quãng dài qua không khí. Các giọt lớn trong mây tán xạ mọi màu như nhau, và đám mây có màu trắng. Ở mặt nước, ánh sáng bị lệch theo định luật khúc xạ, và mỗi màu lệch một chút khác nhau. Từ trong nước, ánh sáng vượt quá góc giới hạn không thể thoát ra. Phần còn lại của chương ghép những điều này lại trong một giọt mưa, và tìm ra góc của cầu vồng.
