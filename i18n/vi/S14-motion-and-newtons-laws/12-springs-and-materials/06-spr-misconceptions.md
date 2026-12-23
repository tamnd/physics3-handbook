---
title: Những quan niệm sai về lò xo và dây
source: content/S14-motion-and-newtons-laws/12-springs-and-materials/06-spr-misconceptions.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Hằng ngày ta kéo lò xo, dây và dây kim loại, nhưng hiếm khi thấy chúng giãn bao nhiêu. Dây thép có vẻ không giãn chút nào. Sợi dây có vẻ truyền lực kéo đi mà bản thân không thay đổi gì. Vì vậy nhiều ý sai về chúng nghe có vẻ đúng. Mỗi khung dưới đây nêu một ý sai, đưa ra bằng chứng phản bác, và chỉ tới mục giải quyết nó.

::: misconception mis:spr-fixed-stretch (Lò xo có độ giãn cố định, dù tải là bao nhiêu)
"Lò xo giãn ra hết cỡ, rồi dừng lại." Hoặc: "vật nặng và vật nhẹ làm lò xo giãn như nhau." Cả hai ý đều sai. Ở @fig:spr-loads, mỗi quả nặng \qty{100}{g} làm lò xo dài thêm cùng một đoạn \qty{3.9}{cm}. Hai quả nặng cho độ giãn gấp đôi một quả, và ba quả cho độ giãn gấp ba. Dây câu cá trong bài thực hành cũng như vậy, @sec:spr-wire-lab. Một túi nước làm dây giãn \qty{9.0}{mm}, còn năm túi làm dây giãn \qty{43.0}{mm}, khoảng gấp năm lần. Dây thép cũng giãn, \qty{2.5}{mm} dưới lực kéo \qty{50}{N}, @ex:spr-steel-wire. Theo định luật Hooke, @law:spr-hooke, độ giãn tỉ lệ thuận với lực, $F = k x$. Điều này đúng tới giới hạn tỉ lệ. Qua giới hạn này, độ giãn tăng nhanh hơn lực. Qua giới hạn đàn hồi, dây vẫn còn dài hơn lúc đầu khi bỏ tải ra, @fig:spr-copper.
:::

::: misconception mis:spr-tension-end (Lực căng lớn hơn ở gần đầu kéo)
"Trong trò kéo co, dây kéo mạnh nhất ở gần đội khỏe hơn." Hoặc: "dây kéo một cái thùng thì kéo ở chỗ bàn tay mạnh hơn ở chỗ thùng." Với dây nhẹ, cả hai ý đều sai. Ở @fig:spr-tug, ba lực kế được nối vào dây: gần đầu trái, ở giữa và gần đầu phải. Cả ba đều chỉ \qty{200}{N}. Mỗi đoạn ngắn của dây nhẹ hầu như không có khối lượng. Vì vậy lực kéo của hai đoạn bên cạnh lên nó phải bằng nhau, ngay cả khi dây đang tăng tốc, @sec:spr-tension. Vậy lực căng như nhau dọc theo cả sợi dây, và dây kéo vật ở mỗi đầu bằng lực căng này. Chỉ trọng lượng của dây nặng mới làm điều này thay đổi. Sợi dây dài thõng xuống vách đá phải giữ phần dưới của chính nó, nên lực căng lớn nhất ở trên cùng. Sự thay đổi này đến từ trọng lượng của dây, không phải từ đầu kéo.
:::

::: misconception mis:spr-thick-material (Dây dày cứng hơn vì vật liệu của nó cứng hơn)
"Dây dày giãn ít hơn, nên nó phải làm bằng vật liệu cứng hơn." Kích thước và vật liệu của dây là hai chuyện khác nhau. @fig:spr-mis-thick vẽ hai dây thép cùng chiều dài, đường kính \qty{0.50}{mm} và \qty{1.00}{mm}, tính theo @eq:spr-stretch. Dưới lực \qty{40}{N}, dây mảnh giãn \qty{2.04}{mm}, còn dây dày giãn \qty{0.51}{mm}, bằng một phần tư. Dây dày có diện tích gấp bốn, nên số chuỗi nguyên tử chia nhau tải cũng gấp bốn, @fig:spr-thick-thin. Ứng suất và biến dạng tỉ đối loại bỏ kích thước của dây. Trên đồ thị ứng suất theo biến dạng tỉ đối, các điểm của cả hai dây nằm trên một đường thẳng. Độ dốc của đường này là suất Young của thép, \qty{200}{GPa}. Một dây thậm chí có thể cứng hơn dây làm bằng vật liệu cứng hơn. Dây đồng đường kính \qty{1.00}{mm} cứng gấp 2,2 lần dây thép mảnh, dù đồng có suất Young nhỏ hơn. Độ cứng $k = EA/L$ của dây phụ thuộc vào kích thước và vật liệu, còn suất Young $E$ chỉ phụ thuộc vào vật liệu, @sec:spr-materials.
:::

::: figure fig:spr-mis-thick {fig=s14-12-mis-thick width=1}
Hai dây thép dài \qty{2.0}{m}, đường kính \qty{0.50}{mm} và \qty{1.00}{mm}, dưới tải tới \qty{40}{N}, tính theo @eq:spr-stretch. (a) Độ giãn theo tải. (b) Ứng suất theo biến dạng tỉ đối của cùng các điểm đó. Hãy so sánh hai đường ở (a) với một đường duy nhất ở (b).
:::

::: misconception mis:spr-pulley-twice (Dây vắt qua ròng rọc kéo mạnh gấp đôi)
"Dây vắt qua ròng rọc rồi quay lại, nên nó kéo xô với lực gấp đôi." Ở @fig:spr-pulley, một cái xô \qty{5.0}{kg} treo đứng yên trên sợi dây vắt qua một ròng rọc nhẹ và trơn. Lực căng là \qty{49}{N}, bằng trọng lượng của xô, và người kéo dây xuống với lực \qty{49}{N}. Lực căng như nhau ở hai bên ròng rọc, @sec:spr-tension. Ròng rọc cố định đổi hướng của lực kéo, không đổi độ lớn của nó. Chỉ có một thứ chịu lực gấp đôi lực căng: giá đỡ của ròng rọc. Hai nhánh dây đều kéo ròng rọc xuống, nên giá đỡ kéo lên với lực \qty{98}{N}. Ròng rọc treo trong một vòng dây thì khác, vì khi đó hai nhánh dây cùng giữ vật. Mỗi nhánh kéo với lực bằng một nửa trọng lượng, nhưng lực căng dọc theo dây vẫn như nhau ở mọi chỗ.
:::
