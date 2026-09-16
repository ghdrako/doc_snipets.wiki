---
tags:
  - jira
---

# Jira

* Jira Work Management (JWM) 
* Jira Software (JSW) and 
* Jira Service Management (JSM) projects 
* Jira Cloud platform REpresentational State Transfer (REST) application programming interface (API) functionality

Projects within Jira fall into three closely related but distinct classes of products. These are JWM, JSW, and JSM.

#### Jira Query Language (JQL)
* https://confluence.atlassian.com/jirasoftwareserver0904/advanced-searching-1188766197.html
* https://atlassianblog.wpengine.com/wp-content/uploads/2022/03/atlassian-jql-cheat-sheet-2.pdf
* https://confluence.atlassian.com/jirasoftwareserver0904/advanced-searching-fields-reference-1188766214.html


Skladnia
```
pole operator warosc

projeky = ABC
```

* operatory: ```=, !=, >, <, IN, NOT IN,~ (zawiera tekst)```
* nawiasy: `( )`

Zamiast podawac konkretnego pola mozna woiac `tekst` wtedy jira wyszukuj po wszystkich polach tekstowych a nie tylko o okreslonej nazwie




A query has three basic parts: fields, operators, and values.

* [Field](https://confluence.atlassian.com/jira064/advanced-searching-720416661.html#AdvancedSearching-fieldfieldsFieldsReference) – Fields are different types of information in the system. Jira fields include priority, fixVersion, issue type, etc.
* [Operator](https://confluence.atlassian.com/jira064/advanced-searching-720416661.html#AdvancedSearching-operatoroperatorsOperatorsReference) – Operators are the heart of the query. They relate the field to the value. Common operators include equals (=), not equals (!=), less than (<), etc.
* Value – Values are the actual data in the query. They are usually the item for which we are looking.
* [Keyword](https://confluence.atlassian.com/jira064/advanced-searching-720416661.html#AdvancedSearching-keywordkeywordsKeywordsReference) – Keywords are specific words in the language that have special meaning. In this post we will be focused on AND and OR.


Zgloszenia ktore sa przypisane do mnie
```
assignee = currentUser() ORDER BY updated DESC
```
```
assignee = currentUser()
assignee=captainjoe
creator  = N140xxxx
project = "TEST"
created > startOfYear() 
updated > startOfMonth()
text ~ "pre-landing report"
text ~ "Jira Software"       # Find all issues that contain the words Jira and Software, in no particular order
text ~ "\"Jira Software\""   # Find all issues that contain the phrase Jira Software  - order id importnt
status=resolved
status IN ("To Do", "In Progress", "Closed")
status changed to "Closed" after -2d
priority in (Blocker, Critical)
assignee is EMPTY and created < -1d  # issues are unassigned and have not been updated in the last day
```
#### Export przestrzeni do pdf-a
* Lewy dolny rog na przetstzrni \code space lub 
<img width="300" height="141" alt="obraz" src="https://github.com/user-attachments/assets/30cfa946-91be-4e9d-97cc-02c74788bd15" />
tam powinien być link Space tools (lub w polskiej wersji np. „Narzędzia przestrzeni”).

Kliknij → wybierz Content Tools (Narzędzia zawartości).

Przejdź do zakładki Export.