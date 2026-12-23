---
title: Ghi chú
source: content/B1-physics-of-everyday-things/09-music/notes.md
source_hash: "e56c3ab2"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
**Mersenne và các định luật của dây.** Năm 1636, Marin Mersenne, một tu sĩ ở Paris, in ra các quy tắc của một dây căng [@mersenne1636]. Tần số tỉ lệ với một chia chiều dài và với căn bậc hai của lực căng. Nó tỉ lệ với một chia căn bậc hai của trọng lượng mỗi đoạn dài. Ông dùng những dây dài và chùng tới mức ông đếm được các dao động của chúng bằng mắt, và từ đó ông tìm ra tần số của các dây ngắn hơn. Đó là ba xu hướng của @eq:mus-fundamental, được tìm ra bằng đo đạc một thế kỉ trước phương trình sóng.

**Helmholtz và các bình cộng hưởng của ông.** Vào những năm 1860, Hermann von Helmholtz hỏi vì sao hai nhạc cụ nghe khác nhau trên cùng một nốt. Ông làm những quả cầu rỗng bằng thủy tinh hay đồng thau, mỗi quả có một miệng rộng và một núm nhỏ để áp vào tai [@helmholtz1885]. Mỗi quả cầu là một bộ cộng hưởng thuộc loại ở @sec:mus-pipes, được lên ở một tần số. Khi áp vào tai, nó làm một hoạ âm của một âm to lên và để các hoạ âm khác nhỏ. Với một bộ những quả cầu như thế, ông có thể tách một nốt ra thành các hoạ âm của nó.

**Rayleigh và đầu hở.** Trong cuốn *Theory of Sound* năm 1877 và 1878, Rayleigh tìm ra các mode của dây và ống [@rayleigh1877; @rayleigh1878]. Trong tập thứ hai, ông chứng tỏ rằng không khí bên ngoài một đầu hở chuyển động cùng không khí bên trong. Ông cũng đặt các cận cho phần hiệu chỉnh của một đầu gắn vào tường. Giá trị $0{,}6133r$ cho một ống mảnh có đầu tự do chỉ có vào năm 1948, từ một lời giải chính xác của Levine và Schwinger [@levine1948].
:::

## Nguồn và tài liệu đọc thêm

- **Âm thanh.** Chương 17 của OpenStax College Physics bàn về tốc độ âm thanh, mức cường độ âm và sóng dừng trong ống [@urone2022]. OpenStax University Physics, Tập 1, trình bày cùng nội dung với nhiều toán hơn trong các Chương 16 và 17 [@ling2016].
- **Tốc độ âm thanh.** Cramer cho tốc độ âm thanh trong không khí thật dưới dạng một công thức [@cramer1993]. Nó tính tới nhiệt độ, áp suất, độ ẩm và khí cacbon điôxit. Bộ dữ liệu `speed-of-sound-air` của M2 được tính từ công thức đó.
- **Nhạc cụ.** Fletcher và Rossing là cuốn sách chuẩn về vật lí của nhạc cụ [@fletcher1998]. Nó bàn về dây cứng, guitar, ống với hiệu chỉnh đầu ống, sáo và clarinet.
- **Helmholtz.** *On the Sensations of Tone* dài nhưng vẫn dễ đọc, và miễn phí [@helmholtz1885]. Phần đầu của nó mô tả các bình cộng hưởng và cách Helmholtz dùng chúng.

## Giới hạn của mô hình

- **Không khí khô.** @eq:mus-sound-speed đúng cho không khí khô coi như một khí lí tưởng. Không khí ẩm nhanh hơn tới 0,66 phần trăm ở $\qty{30}{°C}$, như dữ liệu cho thấy.
- **Một dao động nhỏ.** @eq:mus-string-modes đúng cho một biên độ nhỏ. Một cú gảy mạnh kéo giãn dây, nên lực căng và cao độ của nó lúc đầu cao hơn một chút và giảm dần khi dao động tắt đi.
- **Hai đầu của một dây.** @eq:mus-stiff dành cho hai đầu giữ dây nhưng để nó xoay. Một dây bị kẹp chặt ở hai đầu có các mode còn cao hơn một chút. Ngựa đàn của guitar cũng chuyển động, nên đầu đó không cố định hoàn toàn.
- **Một ống có độ rộng không đổi.** @eq:mus-open-pipe và @eq:mus-closed-pipe đúng cho một ống có độ rộng không đổi. Một ống hình nón, như trong oboe hay saxophone, có mọi hoạ âm, dù lưỡi gà đóng đầu hẹp của nó.
- **Hiệu chỉnh đầu ống.** Giá trị $0{,}6r$ đúng cho một ống mảnh có đầu tự do ở tần số thấp. Một đầu gắn vào một tấm phẳng rộng thêm khoảng $0{,}8r$. Ở tần số cao, phần hiệu chỉnh co lại.
- **Một cái chai nhỏ.** @eq:mus-helmholtz cần một cái chai nhỏ hơn bước sóng nhiều, và phần hiệu chỉnh $1{,}4r$ của nó cho cổ chai là thô. Một cái chai thật có cổ thuôn không có một chiều dài $L_\mathrm{n}$ rõ ràng. Vì vậy mô hình cho cỡ nốt của nó, không cho nốt tới từng phím đàn.

## Ứng dụng ngày nay

- **Ứng dụng lên dây.** Một máy lên dây trên điện thoại ghi một nốt, tìm tần số cơ bản của nó và cho thấy nó cách nốt gần nhất bao xa. Người chơi guitar khi đó vặn khóa, và điều đó thay đổi lực căng như @ex:mus-ten-percent mô tả.
- **Dây đàn.** Người làm dây ghi lực căng của mỗi dây ở nốt và chiều dài của nó, tính từ $\mu$ theo @eq:mus-fundamental, như @tbl:mus-strings làm.
- **Đàn organ.** Một cây organ có một ống cho mỗi nốt trên mỗi bộ âm. Người làm đàn cắt mỗi ống theo chiều dài. Rồi họ lên dây nó bằng một ống bọc hay một nắp lật ở đầu hở, và điều đó thay đổi phần hiệu chỉnh đầu ống.
- **Loa.** Nhiều thùng loa có một ống ngắn ở mặt trước. Không khí trong ống và không khí trong thùng tạo thành một bình cộng hưởng Helmholtz, và nó làm tiếng trầm mạnh thêm gần tần số của nó.
- **Một chiếc ô tô mở một cửa sổ.** Khi chạy nhanh, nó có thể rung ở một nốt trầm, gần đáy vùng nghe được hoặc thấp hơn. Không khí ở cửa sổ là cái nút, và không khí trong xe là lò xo.

## Thảo luận

- Một dây guitar bị đứt khi bạn lên dây. Nhiều khả năng đó là một dây mảnh hay một dây dày, và vì sao?
- Vì sao một cây guitar giữ được cao độ khi căn phòng ấm lên, còn một cây sáo lại lệch cao?
- Hãy đổ nước vào một cái cốc và gõ nó bằng một cái thìa. Rồi thổi ngang một cái chai rỗng và đổ nước vào theo cùng cách đó. Vì sao hai nốt dịch theo hai chiều ngược nhau?
- Một cây đàn xylophone đồ chơi của trẻ em có các thanh kim loại ngắn dần cho các nốt cao hơn. Một cây sáo pan có các ống cũng ngắn dần. Cái gì quyết định cao độ trong mỗi nhạc cụ?
- Một ống organ $\qty{10}{m}$ tạo một nốt dưới vùng nghe được. Vì sao người ta lại làm nó?

## Đi tiếp đến đâu

Nguồn âm quyết định tần số của âm, và không khí mang nó đi với một tốc độ tăng theo $\sqrt{T}$. Một dây cố định ở hai đầu có các mode $f_n = (n/2L)\sqrt{F_\mathrm{T}/\mu}$, tất cả là bội nguyên của tần số cơ bản. Một dây căng hơn kêu cao hơn, theo căn bậc hai của mức tăng lực căng. Không khí trong một ống có các mode riêng của nó. Một ống hở cả hai đầu có mọi hoạ âm, và một ống kín một đầu chỉ có các hoạ âm lẻ, thấp hơn một quãng tám. Một cái chai giữ một cái nút không khí trên một lò xo không khí. Phần còn lại của chương hỏi hỗn hợp các hoạ âm làm gì với âm của một nốt. Nó cũng hỏi các tỉ số tần số tạo nên một thang âm ra sao.
