---
title: Quan niệm sai
source: content/E2-electronics/05-operational-amplifiers/08-opa-misconceptions.md
source_hash: "8d244cfe"
translator: agent
reviewed_by: ""
---

Có bốn ý tưởng sai hay gặp về bộ khuếch đại thuật toán. Mỗi ý tưởng dưới đây đi kèm bằng chứng chống lại nó.

::: misconception mis:opa-joined (Hai đầu vào của bộ khuếch đại thuật toán được nối với nhau)
Quy tắc vàng thứ nhất nói rằng hai đầu vào có cùng hiệu điện thế, và rất dễ hiểu điều đó thành một dây nối giữa chúng. Nhưng một dây nối sẽ mang dòng điện, còn quy tắc thứ hai nói rằng không có dòng điện nào chảy vào các đầu vào. Mỗi đầu vào của MCP6002 chỉ lấy khoảng $\qty{1}{pA}$ (@sec:opa-ideal). Chính đầu ra làm cho hai hiệu điện thế bằng nhau: nó dịch cho tới khi hồi tiếp đưa đầu vào đảo về bằng đầu vào kia. Bỏ hồi tiếp đi thì hai đầu vào có thể chênh nhau nhiều vôn, như trong một bộ so sánh (@fig:opa-open-loop). Đất ảo của bộ khuếch đại đảo là "ảo" cũng vì lẽ ấy. Nó chuyển dòng điện của $R_\mathrm{in}$ sang $R_\mathrm{f}$, chứ không đưa xuống đất (@sec:opa-amplifiers).
:::

::: misconception mis:opa-any-voltage (Đầu ra của bộ khuếch đại thuật toán có thể đạt tới bất kì hiệu điện thế nào)
Đầu ra lấy năng lượng từ nguồn, nên nó không bao giờ vượt ra ngoài nguồn. MCP6002 trên nguồn $\qty{5}{V}$ dừng lại cách mỗi nguồn $\qty{25}{mV}$, còn OPA2134 dừng lại cách hai nguồn $\qty{0.5}{V}$ và $\qty{1.2}{V}$ (@fig:opa-ranges, @sec:opa-real). Một bộ khuếch đại có hệ số khuếch đại 11 với $\qty{0.5}{V}$ ở đầu vào đòi $\qty{5.5}{V}$ và dừng ở $\qty{4.975}{V}$. Một mạch tích phân không có $R_\mathrm{p}$ chạy tới một nguồn trong chưa đầy một giây, do điện áp lệch của nó đẩy đi (@sec:opa-integrator). Đầu ra cũng không thể dịch nhanh hơn tốc độ biến thiên, $\qty{0.6}{V/µs}$ (@fig:opa-slew).
:::

::: misconception mis:opa-rules-always (Hai quy tắc vàng đúng với mọi mạch dùng bộ khuếch đại thuật toán)
Hai quy tắc đến từ vòng hồi tiếp của @eq:opa-loop, và chúng cần hai điều: hồi tiếp âm, và một đầu ra nằm trong dải của nó. Không có hồi tiếp, hoặc với hồi tiếp dương, đầu ra nằm ở một nguồn. Khi đó hai đầu vào chênh nhau đúng bằng những gì mạch đặt lên chúng (@sec:opa-ideal). Khi đầu ra bị kẹt ở một nguồn, vòng hồi tiếp bị đứt, và hai đầu vào cũng tách nhau ra. Trong @lab:opa-integrator khi không có $R_\mathrm{p}$, đầu ra tới một nguồn chỉ trong vài giây. Từ lúc đó, đầu vào đảo không còn bám theo $V_\mathrm{ref}$ nữa. Trước khi dùng hai quy tắc, hãy kiểm tra rằng hồi tiếp đi về đầu vào đảo và đầu ra mà mạch đòi hỏi nằm vừa trong dải.
:::

::: misconception mis:opa-more-gain (Hệ số khuếch đại càng lớn càng tốt)
Hệ số khuếch đại vòng kín lớn hơn phải trả bằng dải thông, theo đúng tỉ lệ. Với MCP6002, hệ số khuếch đại 100 chỉ giữ được tới $\qty{10}{kHz}$, và nó giảm còn 44,7 ở $\qty{20}{kHz}$ (@ex:opa-gbw). Nó cũng nhân điện áp lệch lên: $\qty{4.5}{mV}$ thành $\qty{0.45}{V}$ ở đầu ra (@sec:opa-real). Hai tầng có hệ số khuếch đại 10 tốt hơn một tầng có hệ số khuếch đại 100. Hệ số khuếch đại vòng hở lớn hơn chỉ tốt hơn tới một mức nào đó. Hệ số khuếch đại vòng kín của @ex:opa-sixteen chỉ đổi $0{,}04$ % giữa vi mạch kém nhất và vi mạch điển hình. Một hệ số khuếch đại do hai điện trở sai số 1 % đặt ra không thể chính xác hơn 1 %, dù dùng vi mạch nào.
:::
