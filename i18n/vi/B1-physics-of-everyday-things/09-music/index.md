---
title: Âm nhạc
source: content/B1-physics-of-everyday-things/09-music/index.md
source_hash: "2ea8b13a"
translator: agent
reviewed_by: ""
---

::: figure fig:mus-opening {fig=b1-09-opening width=1}
Trên: một dây đàn guitar vừa được gảy, như một máy ảnh nhanh chụp được, uốn thành vài đường cong thoải giữa lược đàn và ngựa đàn. Dưới: phổ của nốt nhạc, một hàng đỉnh ở một, hai, ba và nhiều lần hơn nữa tần số thấp nhất $\qty{110}{Hz}$. Chiều cao của các đỉnh lấy từ mô hình một dây được gảy ở một phần năm chiều dài, nên đỉnh thứ năm không có. Chuyển động ngang của dây được vẽ phóng to.
:::

Hãy gảy dây La buông của một cây guitar và lắng nghe. Rồi vặn khóa lên dây một chút, để dây kéo mạnh hơn lên cần đàn, và gảy lại. Nốt nhạc cao hơn. Vặn khóa theo chiều kia thì nốt trầm xuống, cho tới khi dây lỏng ra và rè trên các phím đàn. Bấm dây xuống một phím thì nốt lại cao lên. Người chơi guitar nào cũng làm việc này nhiều lần mỗi ngày mà không cần nghĩ. Với mắt thường, dây đàn trong @fig:mus-opening chỉ là một vệt mờ. Một máy ảnh nhanh cho thấy nó uốn thành vài đường cong trơn cùng một lúc.

Vậy câu hỏi của chương này là: vì sao một dây guitar kêu cao hơn khi ta lên dây căng hơn? Câu trả lời có hai phần. Một dây căng hơn truyền sóng nhanh hơn, nên sóng chạy qua dây và quay về sớm hơn. Và một dây bị giữ ở hai đầu chỉ dao động được theo một số hình dạng nhất định, mỗi hình dạng có tần số riêng. Tai nghe tần số thấp nhất trong số đó là cao độ của nốt. Các tần số cao hơn, trộn lẫn vào nó, cho nốt nhạc màu sắc riêng.

Ta bắt đầu với chính âm thanh, một sóng áp suất trong không khí, và với mối liên hệ giữa tần số của nó và cao độ mà ta nghe. Rồi ta tìm các tần số của một dây từ chiều dài, lực căng và khối lượng của nó. Không khí trong một ống hay một cái chai cũng có bộ tần số riêng. Chúng giải thích cây sáo, kèn clarinet và cái chai kêu u u khi ta thổi ngang qua miệng. Ở phần sau của chương ta tách một nốt nhạc thành các thành phần, để thấy vì sao sáo và violin khác nhau trên cùng một nốt. Cuối cùng, ta dựng thang âm nhạc từ các tỉ số tần số.

## Mục tiêu

Sau chương này bạn có thể:

- mô tả âm thanh như một sóng áp suất có tốc độ, tần số và bước sóng, và đọc tốc độ của nó ở mọi nhiệt độ từ dữ liệu;
- giải thích cao độ là tần số của âm thanh, và đặt các nốt của các nhạc cụ vào vùng nghe được;
- dự đoán cao độ của một dây từ lực căng, chiều dài và khối lượng của nó, với tốc độ sóng $v = \sqrt{F_\mathrm{T}/\mu}$ và các mode của hai đầu cố định;
- giải thích cách lên dây guitar bằng khóa, chơi bằng phím, và vì sao các dây có khối lượng khác nhau;
- tìm các mode của ống hở và ống kín với hiệu chỉnh đầu ống, và nốt nhạc của một cái chai;
- giải thích âm sắc là hỗn hợp các hoạ âm, và đọc nó từ phổ trên điện thoại;
- dựng thang âm nhạc từ quãng tám và quãng năm, và giải thích luật bình quân.

## Bạn đã sẵn sàng chưa?

Chương này dùng chu kì của một chuyển động lặp lại, tốc độ là quãng đường chia thời gian, và lực căng của một sợi dây. Nó cũng dùng hàm sin và lôgarit. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại chỗ được ghi sau câu hỏi.

::: check chk:mus-ready
1. Một chiếc xích đu đi lại 25 lần trong một phút. Chu kì và tần số của nó là bao nhiêu? (M2, @sec:sho-solution)
2. Âm thanh đi được $\qty{1.0}{km}$ trong $\qty{2.9}{s}$. Tốc độ của nó là bao nhiêu? (M1, @eq:average-velocity)
3. Một vật $\qty{7.0}{kg}$ treo vào một sợi dây. Lực căng trong dây là bao nhiêu? (M1, @sec:tension)
4. Với những giá trị nào của $x$ giữa 0 và $2\pi$ thì $\sin x = 0$? (Math 3.0, S19 Lượng giác)
5. $\log_{10} 1000$ bằng bao nhiêu? $\log_{10} x$ tăng bao nhiêu khi $x$ được nhân với 10? (Math 3.0, S18 Hàm mũ và lôgarit)
:::

## Dự đoán

Lên một dây guitar tới một nốt, rồi vặn khóa cho tới khi lực căng trong dây lớn gấp đôi. Trước khi đọc tiếp, hãy viết câu trả lời của bạn. Nốt nhạc lên tới gấp đôi tần số, lên nhiều hơn thế, hay ít hơn? Hãy đoán thêm một điều: bạn thổi ngang miệng một cái chai rỗng và nghe một tiếng u trầm. Rồi bạn rót nước vào tới khi chai đầy một nửa và thổi lại. Nốt nhạc cao hơn hay thấp hơn trước? @sec:mus-strings trả lời câu hỏi thứ nhất, và @sec:mus-pipes trả lời câu hỏi thứ hai.
