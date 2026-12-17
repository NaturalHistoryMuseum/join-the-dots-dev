## v1.11.7 (2026-12-17)

### Fix

- adds admin ability to edit tables meta data

### Minor UI Changes

- change admin meta data warning message

## v1.11.6 (2026-11-13)

### Fix

- add error handling to the progressive loading

## v1.11.5 (2026-11-13)

### Fix

- loads all units assigned to user first

## v1.11.4 (2026-11-04)

### Fix

- adds progressive loading to view units page to reduce response time
- change issue table column width
- add the user to the admins issues table

### Refactor

- add incomplete comment

## v1.11.3 (2026-10-27)

### Refactor

- change wording to remove ruff and docformatter formatting conflict
- run updated pre-commit on all files

### CI System(s)

- update pre-commit modules

## v1.11.2 (2026-10-23)

### Fix

- adds a new banner so admin can see the issues on the home page
- move resolved date logic to backend to remove date format issue

### Refactor

- resolve eslint issue with unused component
- remove upcoming enhancements from users help page

### CI System(s)

- specifiy python version in pr actions
- specify the ubuntu version to fix accessibility test
- run accessibility test on specific playwrite image

## v1.11.1 (2026-10-14)

### Fix

- **caching**: add caching to more endpoints and only clear unit data on change

## v1.11.0 (2026-10-13)

### Feature

- add caching to flask and to the largest endpoint

### Fix

- update flask and add redis to requirements

## v1.10.4 (2026-10-08)

### Fix

- fix submit unit draft type mismatch

## v1.10.3 (2026-10-06)

### Fix

- adds commit to add user endpoint

### CI System(s)

- change how sqlalchemy version is set
- ci logs in accessibility test
- increase wait time on start for accessibility tests

## v1.10.2 (2026-09-23)

### Fix

- adds default value for barcode percent if confidence is added

## v1.10.1 (2026-09-22)

### Fix

- resolve all instances of curator filter
- curator filter on manage units page will now show curators

## v1.10.0 (2026-09-04)

### CI System(s)

- adds logging to flask sqlalchemy exception errors

## v1.9.0 (2026-09-03)

### Feature

- **user-management**: adds ability for managers to add users from nhm directory
- **sqlalchemy**: move to sqlalchemy and marshmallow from mysql connector

### Fix

- ensure role_id is not used instead of role level
- remove redundant stats page and minor backend fixes
- run ruff on all files and change query to not error
- resolve prettier running error
- **role-ids**: ensure role_id and role level are used correctly
- data bug fixes and minor formatting changes
- **error-handling**: improved error handling by catching at a global level instead of returing each error in endpoint
- use enum class values for operations instead of string
- remove duplicate dependancy
- dependancies fix, update pyjwt
- change flask version
- change flask version
- resolve dependancies conflict
- various flask fixes and code quality improvements
- various code fixes and major clean up
- full merge from dev to resolve test failures

### Refactor

- formatting
- remove print statements
- convert util function into sqlalchemy
- update select queries to modern approach
- update insert sqlalchemy methods
- replace rescore units sql with sqlalchemy query
- change query from sql to sqlalchemy orm approach
- update delete queries to orm approach
- change sqlalchemy updates to orm method
- **models**: split models into relevant files and add mapping datatype to models

### Docs

- add more info to project readme

### Tests

- reset test files
- change pyjwt version
- change pyjwt version
- readd pymysql import
- add logs to test
- change py version on accessibility test
- add pymysql dependency
- add log to see where failing
- change test python version to match dev

### Build System(s)

- revert py dependencies change
- add logging to accessibility check

### CI System(s)

- centralise pyproject to server folder and change root toml to cz specific

### Chores/Misc

- add docstring to all python functions

## v1.8.2 (2026-05-28)

### Fix

- **powerbi-api**: add new table to the api

### Style

- ensure nhm font across whole app

## v1.8.1 (2026-03-26)

### Fix

- fix bulk edit bug saying no scores when there are
- fixes units table duplication

## v1.8.0 (2026-03-19)

### Feature

- **unit-permissions**: adds ability for managers to bulk edit permissions of units
- **admin-management**: admins can access users rescores and edit them

## v1.7.11 (2026-03-10)

### Fix

- remove console log
- stop button double click by having loading store
- stop users from spamming create rescore
- **date-assessed**: date assessed now check metrics and comments too

## v1.7.10 (2026-03-06)

### Fix

- **draft-scores**: resolves decimal issue in draft scores not reaching 100 percent

## v1.7.9 (2026-03-05)

### Fix

- **auth**: adds display name when creating user
- **management-pages**: adds search to curators on a unit

### Minor UI Changes

- add unit name to top of view unit page

## v1.7.8 (2026-03-02)

### Fix

- **user-accounts**: makes users without person ids selectable

## v1.7.7 (2026-02-25)

### Fix

- **power-bi-api**: add second key for imt use

## v1.7.6 (2026-02-20)

### Fix

- **unit-filtering**: store unit filters until logout for better ux
- **unit-scores**: fixes scores decimal miscalculation

## v1.7.5 (2026-02-18)

### Fix

- **barcode-%**: fix barcode metric showing as decimal

## v1.7.4 (2026-02-13)

### Refactor

- **power-bi-api**: add new tables to power bi api

## v1.7.3 (2026-02-11)

### Fix

- minor fix to ui and add table to power bi api

## v1.7.2 (2026-02-09)

### Fix

- **exports**: fixed export data format and adds mild ui changes

### Tests

- **accessibility-test**: stop accessibility testing on pr

## v1.7.1 (2026-02-02)

### Fix

- **data-export**: improved loading overlay and page layout
- **powerbi**: added new table to powerbi api

## v1.7.0 (2026-01-29)

### Feature

- **exports**: can export data in the app

## v1.6.4 (2026-01-21)

### Minor UI Changes

- remove header buttons from login page

## v1.6.3 (2026-01-19)

### Fix

- incomplete scores will have red modal error for better clarity

### CI System(s)

- manual version update
- manual commitizen version change

## v1.6.2 (2026-01-15)

### Build System(s)

- add name to commitizen file

## v1.6.1 (2026-01-15)

### Fix

- reduced textbox autosave frequency

### Refactor

- **headers**: improve headers accessibility by not skipping levels

## v1.6.0 (2026-01-06)

### Feature

- adds change log and admin management for change log
- adds filtering for draft units

### Fix

- **enhancements-table**: enhancement are now stored dynamically and can be edited by admin
- fixes issue with tablecheckbox selecting units and filtering

### CI System(s)

- move add enhancement button
- commitizen file added for cicd pipeline

## v1.5.0 (2025-12-18)

### Feature

- allows for comments to be added when adding units and can save imcomplete scores as drafts
- **draft-units**: adds ability to add draft units

### Fix

- **curator-field**: editors field updated by curator field change

## v1.4.1 (2025-12-08)

### Fix

- **issues-management**: can edit and manage issues in the admin area

### Refactor

- remove redundant code comments

### Docs

- change file types for documentation
- removing diagram images

## v1.4.0 (2025-11-28)

### Feature

- **delete-modal**: adds justification textbox to delete action
- lets admins edit everyones permissions
- **issues**: add admin ability to see and manage issues

### Fix

- admin able to see all units to rescore
- **admin-unit-management**: admins can now edit any unit

## v1.3.0 (2025-11-21)

### Feature

- **guidance**: add ability to include recording embed link to guidance

## v1.2.0 (2025-11-20)

### Feature

- **guidance**: added admin ability to edit guidance stored in a table

### Refactor

- add main tag to app

## v1.1.1 (2025-11-13)

### Fix

- **help-page**: resolve issue of md content not showing on help page

### Refactor

- bump cz version change

## v1.1.0 (2025-11-13)

### Feature

- adds ability to raise issues in the app
- **help-page**: add guidance and issues to help page
- help page concept added

### Refactor

- ruff file formatting

### Minor UI Changes

- move issue modal button

## v1.0.1 (2025-11-07)

### Minor UI Changes

- change page title

## v1.0.0 (2025-11-07)

### Minor UI Changes

- remove login prod error

## v0.6.4 (2025-11-07)

### Fix

- stopping % loophole to add over 100

### Minor UI Changes

- remove login prod error

## v0.6.3 (2025-11-07)

### Fix

- **rescore-metrics**: fixes errors for metrics and adds warning for %'s

## v0.6.2 (2025-11-06)

### Fix

- remove actions for only one unit rescore

## v0.6.1 (2025-11-06)

### Fix

- pre live final fixes

## v0.6.0 (2025-11-05)

### Feature

- managers can upgrade viewers permissions
- **power-bi-api**: add new flexible data api

## v0.5.2 (2025-11-03)

### Fix

- **accessibility**: fixed accessibility issue on criterion modal
- **login**: fix for new viewers not being able to access application

## v0.5.1 (2025-11-03)

### Minor UI Changes

- Adding warning message to login page

## v0.5.0 (2025-11-03)

### Feature

- **power-bi-api**: added multiple endpoints to facili tate reporting
- **power-bi-api**: adding more apis for the power bi data
- **rescore-management**: added ability to mark no change on units
- add selected units count to table comp
- remove last rescore total
- bulk unit scores warning messages appear when changes made
- rename department to discipline
- **unit-actions**: unit actions will not perform on open rescore units
- **audit-tracking**: app data changes tracked in audit tables

### Fix

- revert the front end env variables to use vite
- **headers**: change how headers are managed in app
- fix action modals listing too many units and rescore table select issue
- fix removing editors and restrict user role changes
- multiple fixes from uat feedback
- **front-end-env-vars**: front end ev variables now passed through config that will be serviced through k8s
- unit permissions fetch fix

### Refactor

- refactor ruff formatting
- formatting and removing redundant file
- moving modal comps to own folder

### Minor UI Changes

- **accessibility**: changes based on accessibility review

## v0.4.1 (2025-10-20)

### Fix

- temp fix for api url issue

## v0.4.0 (2025-10-10)

### Feature

- api for powerbi to access db started

### Fix

- change how the user/person tables are used by the app
- adding more simple powerbi data api

### Refactor

- removing sql queries and gitignoring them
- removing old view unit tabs
- removing accidental backend build folder
- updating packages for security

### Chores/Misc

- change api url into the env variables

## v0.3.2 (2025-09-26)

### Build System(s)

- **deps**: bump form-data from 4.0.1 to 4.0.4

## v0.3.1 (2025-09-19)

### Fix

- adding unit - adding scores will now add up to 100%

## v0.3.0 (2025-09-18)

### Feature

- users can submit changes to assigned units

### Fix

- fix account page, rescore issues and other minor fixes

## v0.2.5 (2025-09-16)

### Fix

- unit action will duplicate scores corrently and assigned units listed on account page

## v0.2.4 (2025-09-16)

### Fix

- fixes issues on account and view unit

## v0.2.3 (2025-09-11)

### Refactor

- change endpoints to k8s

## v0.2.2 (2025-09-11)

### Fix

- literal logic error fix for build

## v0.2.1 (2025-09-11)

### Build System(s)

- adding package.find to pyproject

## v0.2.0 (2025-09-11)

### Feature

- name and email checked against o365 and will update if different
- improving help text
- user permissions functionality completed
- user management page added for managers
- account page dropdowns functional
- account page reformmated, message overlay now based on store
- unit permissions page completed and hooked in, fixed rescore not saving
- assigning editors now submits to db
- curator assignment added to view unit page
- score viewability improved
- rescore page improvements - review, errors and ui changed
- remove vue js dev tools
- unit actions will reload the view units table
- unit actions added - improvement to viewing units
- view unit fields rendered dynamically from config
- adding units functionality added
- minor improvements to rescore page and bulk edit modal
- action button colour changed
- **rescore-criterion**: criterion code added into rescore criterions
- **bulk-edit**: adding selected units to bulk edit review
- add stepper to rescore and other various changes
- view unit mentions editing if user able to
- **rescore-page**: review proccess added to rescore
- **view-unit-editability**: unit fields will only be editable if the user is assinged the unit
- **tablecheckbox**: table checkbox only allows assinged units to be selected
- **tablecheckbox-rows-per-page-option**: rows per page for the table comp now stores the row number in local storage
- testing commit

### Fix

- fix unit search on account page and mistaken decimals on rescore
- removed red error when adding scores on new unit page
- various fixes to spelling and functionality - new unit assigned editor now mandatory
- adding extension to required list
- only reset rank data if a change is made - fixes scores being overwritten by saving
- token issue resolved
- resolve csrf token issue
- **login-system**: access token refresh issue temp changess
- **sidebar-filter-and-account-page**: minor fixes to the search and select boxes
- generic fixes to remove errors
- typo in requirements
- temporarily adding flask requirements back in
- pagination with table checkbox fixed

### Refactor

- readded toml to project
- refactored code formatting, adjusted pyproject
- change endpoints for k8s
- refaction config
- removing unused add unit files
- removed prints and console logs
- removing commented code
- code changes to attempt csrf fix
- flask_jwt_extended added to improve route security
- changed api to k8s endpoints
- backend code improvements
- **flask-config**: remove dot env import
- config and extensions improved
- pre-commit changes applied
- k8s endpoints added
- **view-units-table**: viewunits table split into separate components

### Style

- pre commit formatting

## v0.1.0 (2025-06-19)

### Feature

- actions modal added
- warning added for required fields
- Saving changes added to units and save message displayed
- footer added
- Architecture diagram added
- Remove old app flask file
- Docs added
- Bulk rescore submits scores, messages componet created
- Generic cleanup, Rescore now submits data, Bulk Rescore started. (local endpoints)
- Rescore process added. Login page added. (k8s endpoints)
- fields for view unit page complete (local endpoints)
- additions to view unit page
- View unit page improvements and various fixes
- View units and Rescore have major design and functionality overhauls.
- various front end additions, backend now allows reloading user details without log out
- tabs, login and report exports added
- Azure login added. Various small front end changes
- login system added with azure. will store the user details in the local storage
- flask backend modulised for better management. Additional front end changes
- Added git ignore file and config managment

### Fix

- view unit component broken up into many sub components
- score changes returned to bulk modal
- toptabs now don't error when no unit provided

### Style

- fix trailing whitespace and file endings on other files
- python formatting
- prettier formatting

### Build System(s)

- update vue devtools to add compatibility with vite 6
- update name and version of node project
- add pyproject.toml and move dependencies
- Adding session secret (k8s endpoints)
- fixing python requirements
- fix spelling error in endpoints
- add host to server run file
- workaround for auth not pulling from app config
- fix mismatch in db variables
- auth now uses app config
- configured endpoints for k8s url
- add mysql-connector to requirements
- remove unneeded dependencies

### CI System(s)

- install npm packages in pr validation workflow
- add node setup to pr validation
- add github workflow configs

### Chores/Misc

- set major_version_zero while project is in dev
- use npm cz version provider with pyproject as additional file
- fix eslint error
- limit eslint to src folder
- format eslint and editorconfig files
- add pre-commit config
- ignore when eslint ignores files
- update prettier config and add plugin to organise imports
- rename .prettierrc
- use generic eslint prettier config
- add a license
- ignore .egg-info
- update editorconfig to match prettier default options
