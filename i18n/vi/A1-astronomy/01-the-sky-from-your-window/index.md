---
title: Bầu trời từ cửa sổ nhà bạn
source: content/A1-astronomy/01-the-sky-from-your-window/index.md
source_hash: "3b6d837b"
translator: agent:m1ch12
reviewed_by: ""
---

::: figure fig:sky-opening {fig=a1-01-opening width=1}
Bầu trời phía bắc Hà Nội trong đêm 1 tháng 1 năm 2027, từ 20:00 đến 23:00, như một máy ảnh đặt trên chân máy ghi lại trong một chồng ảnh. Các vệt sao được tính bằng `skychart`, cho các sao sáng của Bright Star Catalogue. Mỗi ngôi sao vẽ một cung tròn, và mọi đường tròn có chung một tâm, thiên cực bắc, cao $\qty{21}{°}$ trên đường chân trời. Polaris, ở gần tâm, hầu như không di chuyển.
:::

Hãy đặt một điện thoại lên chân máy, hướng nó về phía bắc trong một đêm quang và để nó chụp một ảnh sau mỗi 30 s trong ba giờ. Chồng các ảnh lên nhau, và các ngôi sao vẽ nên những cung tròn, như trên @fig:sky-opening. Các cung này không ngẫu nhiên. Chúng là những phần của các đường tròn, và mọi đường tròn có cùng một tâm. Một ngôi sao gần tâm vẽ một cung ngắn, và một ngôi sao xa tâm vẽ một cung dài. Trong ba giờ, mỗi cung quay được cùng một góc, khoảng $\qty{45}{°}$, tức một phần tám vòng. Bầu trời quay như một vật rắn duy nhất, quanh một điểm.

Câu hỏi của chương này là: vì sao các ngôi sao quay quanh một điểm? Câu trả lời ngắn là Trái Đất quay và chúng ta quay cùng với nó. Điểm đó là chỗ trên bầu trời mà trục của Trái Đất chỉ tới. Câu trả lời dài hơn là nội dung của chương. Nó cho bạn một mô hình của bầu trời, một cách gọi tên mọi điểm trên đó, và một chiếc đồng hồ chạy theo các vì sao chứ không theo Mặt Trời. Với chúng, bạn có thể nói một ngôi sao đứng ở đâu vào bất kì lúc nào, từ bất kì nơi nào. Bạn có thể giải thích vì sao Mặt Trời lên cao vào tháng 6 và thấp vào tháng 12, và bạn có thể tìm vĩ độ của mình từ thiên cực bằng một điện thoại.

## Mục tiêu

Sau chương này, bạn có thể:

- mô tả bầu trời như một thiên cầu, và nói mô hình này đúng ở điểm nào và che giấu điều gì;
- cho một vị trí trên bầu trời bằng độ cao và góc phương vị, và bằng xích kinh và xích vĩ, và đổi cặp này sang cặp kia bằng một phép quay vectơ;
- chỉ ra rằng độ cao của thiên cực bằng vĩ độ, và đo vĩ độ của bạn với sai số khoảng $\qty{1}{°}$ bằng một điện thoại;
- phân biệt ngày sao với ngày mặt trời, giải thích 3 phút 56 giây chênh lệch giữa chúng, và tính giờ sao địa phương;
- theo dõi Mặt Trời suốt một năm trên hoàng đạo, và giải thích các mùa bằng độ nghiêng của trục, không phải bằng khoảng cách;
- phát biểu rằng trục của Trái Đất chuyển động trên một mặt nón, gọi là tuế sai, với chu kì khoảng 25 800 năm.

## Bạn đã sẵn sàng chưa?

Chương này dùng góc tính bằng độ và radian, sin và cosin của một góc, vectơ đơn vị và tích vô hướng, và sự quay của Trái Đất từ M1. Hãy thử làm các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại chỗ được nêu sau câu hỏi đó.

::: check chk:sky-ready
1. Viết $\qty{1}{°}$ bằng radian, và $\qty{1}{rad}$ bằng độ. (math3:S16)
2. Một tam giác vuông có cạnh huyền bằng 1 và góc $\qty{30}{°}$ ở một đỉnh. Tìm cạnh đối diện góc đó và cạnh kề với nó. (math3:S19)
3. Hai vectơ đơn vị hợp với nhau góc $\qty{60}{°}$. Tìm tích vô hướng của chúng. Các vectơ $(1, 0, 0)$ và $(\cos\theta, \sin\theta, 0)$ đều là vectơ đơn vị: tích vô hướng của chúng bằng bao nhiêu? (math3:S19)
4. Trái Đất quay một vòng trong khoảng 24 giờ. Tìm tốc độ góc của nó theo độ trên giờ và theo radian trên giây. (M1, Chương 8)
5. Một điểm trên đường tròn bán kính $R$ quay được góc $\theta$ quanh tâm. Cung mà nó vẽ ra dài bao nhiêu? (math3:S16)
:::

## Dự đoán

@fig:sky-predict cho thấy bầu trời Hà Nội lúc 20:00 vào một đêm tháng 1, với ba ngôi sao được đánh dấu. Sao 1 là Kochab, thấp ở phía bắc và cách thiên cực $\qty{16}{°}$. Sao 2 là Betelgeuse, cao ở phía đông. Sao 3 là Canopus, thấp trên đường chân trời ở phía nam.

::: figure fig:sky-predict {fig=a1-01-predict width=0.9}
Bầu trời Hà Nội lúc 20:00 ngày 1 tháng 1 năm 2027, vẽ thành một dải chạy trọn một vòng đường chân trời, với hướng bắc ở cả hai đầu. Sao 1 là Kochab ở phía bắc, sao 2 là Betelgeuse ở phía đông và sao 3 là Canopus thấp ở phía nam. Dấu chữ thập đánh dấu thiên cực bắc.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Những ngôi sao nào trong ba ngôi sao này lặn trước bình minh, và ngôi sao nào ở trên bầu trời suốt đêm? Trong hai ngôi sao lặn, ngôi sao nào ở trên đường chân trời lâu hơn, và nó ở trên đó khoảng bao lâu? @sec:sky-celestial-sphere trả lời câu hỏi thứ nhất, và @sec:sky-coordinates trả lời hai câu còn lại.
